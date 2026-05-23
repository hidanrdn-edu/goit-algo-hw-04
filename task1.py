import argparse
import shutil
from pathlib import Path


def parse_args() -> argparse.Namespace:
	parser = argparse.ArgumentParser(
		description="Recursively copy files into extension-based folders."
	)
	parser.add_argument("source", help="Path to the source directory")
	parser.add_argument(
		"destination",
		nargs="?",
		default="dist",
		help="Path to the destination directory (default: dist)",
	)
	return parser.parse_args()


def get_extension_folder(file_path: Path) -> str:
	extension = file_path.suffix.lower().lstrip(".")
	return extension or "no_extension"


def unique_target_path(target_dir: Path, source_file: Path) -> Path:
	target_file = target_dir / source_file.name
	counter = 1

	while target_file.exists():
		target_file = target_dir / f"{source_file.stem}_{counter}{source_file.suffix}"
		counter += 1

	return target_file


def copy_files_recursively(source_dir: Path, destination_root: Path) -> int:
	copied_files = 0

	try:
		for item in source_dir.iterdir():
			try:
				if item.resolve() == destination_root:
					continue

				if item.is_dir():
					copied_files += copy_files_recursively(item, destination_root)
				elif item.is_file():
					target_dir = destination_root / get_extension_folder(item)
					target_dir.mkdir(parents=True, exist_ok=True)
					shutil.copy2(item, unique_target_path(target_dir, item))
					copied_files += 1
			except (PermissionError, OSError) as error:
				print(f"Skipping {item}: {error}")
	except (PermissionError, OSError) as error:
		print(f"Cannot access {source_dir}: {error}")

	return copied_files


def main() -> None:
	args = parse_args()
	source_dir = Path(args.source).expanduser().resolve()
	destination_root = Path(args.destination).expanduser().resolve()

	if not source_dir.exists() or not source_dir.is_dir():
		raise SystemExit(f"Source directory does not exist: {source_dir}")

	if source_dir == destination_root:
		raise SystemExit("Source and destination directories must be different.")

	try:
		destination_root.mkdir(parents=True, exist_ok=True)
	except (PermissionError, OSError) as error:
		raise SystemExit(f"Cannot create destination directory {destination_root}: {error}") from error

	copied_files = copy_files_recursively(source_dir, destination_root)
	print(f"Copied {copied_files} file(s) to {destination_root}")


if __name__ == "__main__":
	main()
