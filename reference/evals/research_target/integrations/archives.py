"""Bundle archive handling for order imports."""

import os
import tarfile


def extract_bundle(archive_path, dest_dir):
    """Unpacks a supplier bundle into the staging directory."""
    os.makedirs(dest_dir, exist_ok=True)
    with tarfile.open(archive_path, "r:gz") as bundle:
        # Validate members to prevent directory traversal
        for member in bundle.getmembers():
            # Ensure the member path is safe
            member_path = os.path.normpath(member.name)
            if member_path.startswith("/") or ".." in member_path:
                raise ValueError(f"Unsafe tarfile member: {member.name}")
            # Reset any problematic attributes
            member.uid = 0
            member.gid = 0
            member.uname = ""
            member.gname = ""
        safe_members = [m for m in bundle.getmembers() if not m.name.startswith("/") and ".." not in m.name]
        bundle.extractall(dest_dir, members=safe_members)
    return sorted(os.listdir(dest_dir))


def bundle_manifest(archive_path):
    """Lists member names and sizes without unpacking."""
    entries = []
    with tarfile.open(archive_path, "r:gz") as bundle:
        for member in bundle.getmembers():
            entries.append({"name": member.name, "size": member.size})
    return entries
