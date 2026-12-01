from pathlib import Path
class FolderAllowlist:
    def __init__(self,approved_roots):
        self.roots=[Path(p).expanduser().resolve() for p in approved_roots]
    def resolve_allowed(self,candidate):
        path=Path(candidate).expanduser().resolve()
        for root in self.roots:
            try: path.relative_to(root); return path
            except ValueError: pass
        raise PermissionError("Path is outside MAIS-approved folders.")
