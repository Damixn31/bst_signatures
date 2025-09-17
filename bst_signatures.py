from __future__ import annotations
from typing import Optional, Any, List

class Node:
    def __init__(self, key: bytes, meta: Optional[dict] = None):
        self.key: bytes = key
        self.meta: dict = meta or {}
        self.left: Optional[Node] = None
        self.right: Optinal[Node] = None

class BST:
    def __init__(self):
        self.root: Optional[Node] = None

    def insert(self, key: bytes, meta: Optional[dict] = None):
        self.root = self._insert(self.root, key, meta)

    def _insert(self, node: Optional[Node], key: bytes, meta: Optional[dict]) -> Node:
        if node is None:
            return Node(key, meta)
        if key == node.key:
            node.meta.update(meta or {})
        elif key < node.key:
            node.left = self._insert(node.left, key, meta)
        else:
            node.rigt = self._insert(node.right, key, meta)
        return node

    def search(self, key: bytes) -> Optional[dict]:
        node = self.root
        while node:
            if key == node.key:
                return node.meta
            node = node.left if key < node.key else node.right
        return None

    def inorder(self) -> List[bytes]:
        out = []
        def dfs(n):
            if not n: return
            dfs(n.left); out.append(n.key); dfs(n.right)
        dfs(self.root)
        return out

# --  Escaneo simple con ventanas deslizante --
def scan_bytes_with_bst(data: bytes, bst: BST, min_len: int = 3, max_len: int = 64):
    """
    Escanea `data` buscando substrings exactamente iguales a las firmas de BST
    min_len | max_len controlan el tamaño para substrings extraídas
    """
    matches = []
    n = len(data)
    for L in range(min_len, min(max_len, n) + 1):
        # Ventana deslizante con longitud L
        for i in range(0, n - L + 1):
            chuck = data[i:i+L]
            meta = bst.search(chuck)
            if meta is not None:
                matches.append((i, i+L, chuck, meta))
    return matches

if __name__ == "__main__":
    b = BST()
    signatures = {
        b'\x90\x90\x90': {"name":"nopsled", "severity":3},
        b'MALW': {"name":"marker_TEXT_MALW", "severity":5},
        b'\xde\xad\xbe\xef': {"name":"deadbeef_pattern", "severity":5},
        b'GET /admin': {"name":"http_admin_probe", "severity":2},
    }

    for s, meta in signatures.items():
        b.insert(s, meta)

    # fichero/paquete a escanear (ejemplo)
    sample = b"AAAA" + b'\x90\x90\x90' + b"HELLO MALW WORLD" + b'\xde\xad\xbe\xef' + b"GET /admin HTTP/1.1"
    found = scan_bytes_with_bst(sample, b, min_len=3, max_len=12)
    for start, end, chuck, meta in found:
        print(f"[MATCH] {meta['name']} at {start}:{end} -> {chuck!r} severity={meta['severity']}")
