"""Model the threshold count for one complete alarm evaluation window."""
import argparse


def evaluate(samples, threshold, required):
    if not 1 <= required <= len(samples):
        raise ValueError("Breaching datapoints must be between 1 and the window size")
    breaches = sum(value > threshold for value in samples)
    state = "ALARM" if breaches >= required else "OK"
    return state, breaches


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--required", type=int, required=True)
    parser.add_argument("--threshold", type=float, default=80)
    parser.add_argument("samples", type=float, nargs="+")
    args = parser.parse_args()
    try:
        state, count = evaluate(args.samples, args.threshold, args.required)
    except ValueError as error:
        parser.error(str(error))
    print(f"{state}: {count}/{len(args.samples)} periods breached; {args.required} required")


if __name__ == "__main__":
    main()
