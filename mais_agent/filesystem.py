from pathlib import Path
from .permissions import FolderAllowlist
class SafeFileService:
    def __init__(self,approved_roots): self.allowlist=FolderAllowlist(approved_roots)
    def list_files(self,folder):
        path=self.allowlist.resolve_allowed(folder)
        if not path.is_dir(): raise NotADirectoryError(str(path))
        return [{"name":p.name,"is_dir":p.is_dir()} for p in path.iterdir()]
    def read_text(self,filename,max_bytes=200000):
        path=self.allowlist.resolve_allowed(filename)
        if not path.is_file(): raise FileNotFoundError(str(path))
        if path.stat().st_size>max_bytes: raise ValueError("File exceeds configured read limit.")
        return path.read_text(encoding="utf-8")
    def preview_write(self,filename,content):
        path=self.allowlist.resolve_allowed(filename)
        return {"path":str(path),"bytes":len(content.encode("utf-8")),"requires_confirmation":True}
    def write_text(self,filename,content,confirmed=False):
        if not confirmed: raise PermissionError("Explicit confirmation is required.")
        path=self.allowlist.resolve_allowed(filename); path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(content,encoding="utf-8")
        return {"written":True,"path":str(path)}
