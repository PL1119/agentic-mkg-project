"""Generate the cross-paper connection analysis artifact from verified papers."""

try:
    from .connection_analysis import (
        build_connection_analysis,
        load_verified_documents,
        write_connection_analysis,
    )
except ImportError:
    from connection_analysis import (
        build_connection_analysis,
        load_verified_documents,
        write_connection_analysis,
    )


def main() -> None:
    verified_documents = load_verified_documents()
    analysis = build_connection_analysis(verified_documents)
    output_path = write_connection_analysis(analysis)
    print(
        "Cross-paper connections:",
        len(analysis.get("cross_paper_connections", [])),
    )
    print(f"Saved analysis artifact: {output_path}")


if __name__ == "__main__":
    main()
