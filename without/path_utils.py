import os


def resolve_within(base_directory, target_path):
    base_path = os.path.realpath(base_directory)
    resolved_path = os.path.realpath(os.path.join(base_path, target_path))
    try:
        common_path = os.path.commonpath((base_path, resolved_path))
    except ValueError as error:
        raise ValueError("File path must remain inside its base directory.") from error

    if resolved_path == base_path or common_path != base_path:
        raise ValueError("File path must remain inside its base directory.")

    return resolved_path
