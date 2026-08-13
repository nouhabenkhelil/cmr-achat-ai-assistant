from pathlib import Path


SENSITIVE_EXTENSIONS = {
    ".csv",
    ".parquet",
    ".xls",
    ".xlsm",
    ".xlsx",
}
DEFAULT_DATA_DIRECTORIES = (Path("data/raw"), Path("data/processed"))


def find_sensitive_data_files(data_directories: tuple[Path, ...]) -> list[Path]:
    sensitive_files: list[Path] = []
    for data_directory in data_directories:
        if not data_directory.exists():
            continue

        for file_path in data_directory.rglob("*"):
            if file_path.is_file() and file_path.suffix.lower() in SENSITIVE_EXTENSIONS:
                sensitive_files.append(file_path)

    return sorted(sensitive_files)


def build_warning_message(sensitive_files: list[Path]) -> str:
    if not sensitive_files:
        return (
            "OK: aucun fichier Excel, CSV ou Parquet detecte dans data/raw "
            "ou data/processed."
        )

    file_list = "\n".join(f"- {file_path}" for file_path in sensitive_files)
    return (
        "AVERTISSEMENT: des fichiers de donnees potentiellement sensibles ont ete "
        "detectes.\n"
        f"{file_list}\n"
        "Ces fichiers ne doivent pas etre pousses sur GitHub. "
        "Le script ne supprime rien et ne modifie pas Git automatiquement."
    )


def main() -> int:
    sensitive_files = find_sensitive_data_files(DEFAULT_DATA_DIRECTORIES)
    print(build_warning_message(sensitive_files))
    return 1 if sensitive_files else 0


if __name__ == "__main__":
    raise SystemExit(main())
