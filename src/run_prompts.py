"""Run both prompting strategies on all three paper pairs.

Requires an OpenAI-compatible chat-completions endpoint. Example:
  pip install openai
  export OPENAI_API_KEY='...'
  python src/run_prompts.py --model gpt-4.1

For a local OpenAI-compatible server, also pass --base-url.
The script keeps the same paper text fixed across both strategies.
"""
import argparse
import json
import os
from pathlib import Path
from openai import OpenAI

ROOT = Path(__file__).resolve().parents[1]


def load_prompt(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default=os.getenv("OPENAI_MODEL", "gpt-4.1"))
    parser.add_argument("--base-url", default=os.getenv("OPENAI_BASE_URL"))
    parser.add_argument("--output", default="data/rerun_outputs.json")
    args = parser.parse_args()

    client_args = {"api_key": os.getenv("OPENAI_API_KEY", "local-not-required")}
    if args.base_url:
        client_args["base_url"] = args.base_url
    client = OpenAI(**client_args)

    pairs = json.loads((ROOT / "data/pairs.json").read_text(encoding="utf-8"))
    strategies = {
        "zero_shot": load_prompt(ROOT / "prompts/strategy_1_zero_shot.txt"),
        "evidence_first": load_prompt(ROOT / "prompts/strategy_2_evidence_first.txt"),
    }
    outputs = []
    for pair in pairs:
        for strategy_name, template in strategies.items():
            prompt = template.format(
                paper_a_text=pair["paper_a"]["text"],
                paper_b_text=pair["paper_b"]["text"],
            )
            response = client.chat.completions.create(
                model=args.model,
                temperature=0,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": "You are a careful scientific-literature analyst. Return valid JSON only."},
                    {"role": "user", "content": prompt},
                ],
            )
            raw = response.choices[0].message.content
            outputs.append({
                "pair_id": pair["pair_id"],
                "strategy": strategy_name,
                "model": args.model,
                "output": json.loads(raw),
            })
    destination = ROOT / args.output
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(json.dumps(outputs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(outputs)} outputs to {destination}")


if __name__ == "__main__":
    main()
