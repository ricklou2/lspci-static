#!/usr/bin/env python3
"""把 pci.ids 转成 C 源文件，并给 names-parse.c 打内嵌补丁（只需一次）。"""
import sys, re

ids_path = sys.argv[1]
out_c = sys.argv[2]
src = sys.argv[3]

data = open(ids_path, 'rb').read()
lines = []
for chunk in data.split(b'\n'):
    esc = chunk.replace(b'\\', b'\\\\').replace(b'"', b'\\"')
    lines.append(b'"' + esc + b'\\n"')
open(out_c, 'w').write(
    '/* 自动生成：内嵌 pci.ids */\n'
    '#include "pci.h"\n'
    'const char pci_ids_embedded[] =\n' + b'\n'.join(lines).decode('latin-1') + ';\n'
    'const unsigned long pci_ids_embedded_len = sizeof(pci_ids_embedded) - 1;\n'
)

# 把 pci_open 改成从内存加载
text = open(src).read()
if 'pci_open_embedded' in text:
    print('already patched'); sys.exit(0)

anchor = '#define pci_open(a)\t\tfopen(a->id_file_name, "r")\n#define pci_close(f)\t\tfclose(f)'
patch = '''/* 内嵌 pci.ids：直接 fmemopen 内存块 */
extern const char pci_ids_embedded[];
extern const unsigned long pci_ids_embedded_len;
static pci_file pci_open(struct pci_access *a)
{
  (void) a;
  return fmemopen((void *) pci_ids_embedded, pci_ids_embedded_len, "r");
}
#define pci_open(a)\t\tpci_open(a)
#define pci_close(f)\t\tfclose(f)'''
assert anchor in text, 'anchor not found'
text = text.replace(anchor, patch)
open(src, 'w').write(text)
print('patched', src)
