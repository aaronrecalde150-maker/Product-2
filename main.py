"""Run the tool:

    python main.py test_photos --target 5

It reads every photo in the folder, writes report.csv, and counts the photos
in the "selected" folder against your target number.
"""
import argparse
import csv
from pathlib import Path

from analyze import IMAGE_TYPES, fingerprint, group_photos, load_small, score_photo


def find_photos(folder):
    """Photos in a folder, in filename order (which is shooting order)."""
    return sorted(p for p in Path(folder).iterdir()
                  if p.is_file() and p.suffix.lower() in IMAGE_TYPES)


def main():
    parser = argparse.ArgumentParser(description="Help sort through a photo shoot.")
    parser.add_argument("folder", help="folder with the photos from the shoot")
    parser.add_argument("--target", type=int, default=0,
                        help="how many photos you want to select (e.g. the client's package size)")
    parser.add_argument("--selected", default=None,
                        help="folder holding your chosen photos (default: <folder>/selected)")
    parser.add_argument("--min-sharpness", type=float, default=60.0,
                        help="photos scoring below this are flagged as blurry")
    args = parser.parse_args()

    folder = Path(args.folder)
    selected_folder = Path(args.selected) if args.selected else folder / "selected"

    # 1. Read and score every photo
    names, scores, prints = [], [], []
    for path in find_photos(folder):
        img = load_small(path)
        if img is None:
            print(f"Skipping {path.name}: could not read it")
            continue
        names.append(path.name)
        scores.append(score_photo(img))
        prints.append(fingerprint(img))

    if not names:
        print("No photos found.")
        return

    # 2. Group similar photos and find the sharpest photo in each group
    groups = group_photos(prints)
    best = {}
    for name, (sharp, _, _), group in zip(names, scores, groups):
        if group not in best or sharp > best[group][1]:
            best[group] = (name, sharp)

    # 3. Write report.csv
    rows = []
    for name, (sharp, dark, bright), group in zip(names, scores, groups):
        notes = []
        if sharp < args.min_sharpness:
            notes.append("blurry")
        if dark > 0.25:
            notes.append("too dark")
        if bright > 0.25:
            notes.append("too bright")
        sharpest = best[group][0] == name
        group_size = groups.count(group)
        if notes:
            suggestion = "check: " + ", ".join(notes)
        elif group_size > 1 and not sharpest:
            suggestion = "similar shot is sharper"
        else:
            suggestion = "good candidate"
        rows.append([name, group, round(sharp, 1), suggestion])

    with open(folder / "report.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["photo", "group", "sharpness", "suggestion"])
        writer.writerows(rows)

    # 4. Print a summary
    print(f"Looked at {len(names)} photos in {len(set(groups))} groups.")
    print(f"  good candidates: {sum(r[3] == 'good candidate' for r in rows)}")
    print(f"  need a check:    {sum(r[3].startswith('check') for r in rows)}")
    print(f"  similar, softer: {sum(r[3] == 'similar shot is sharper' for r in rows)}")
    print(f"Report saved to {folder / 'report.csv'}")

    # 5. Count selections against the target
    if args.target:
        chosen = len(find_photos(selected_folder)) if selected_folder.is_dir() else 0
        needed = args.target - chosen
        print(f"\nSelected: {chosen} of {args.target}")
        if needed > 0:
            print(f"You need {needed} more.")
        elif needed == 0:
            print("You have exactly the number you wanted.")
        else:
            print(f"You are {-needed} over your target.")


if __name__ == "__main__":
    main()
