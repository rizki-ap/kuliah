import sys, zipfile, re, shutil
src = sys.argv[1]; tmp = src + ".tmp"
zin = zipfile.ZipFile(src); zout = zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED)
pat_p = re.compile(r"<a:p>(.*?)</a:p>", re.S)
pat_ppr = re.compile(r"<a:pPr\b[^>]*/>|<a:pPr\b[^>]*>.*?</a:pPr>", re.S)
n = 0
def fix(m):
    global n
    body = m.group(1); first = re.match(r"\s*(<a:pPr\b[^>]*/>|<a:pPr\b[^>]*>.*?</a:pPr>)", body, re.S)
    head = first.group(0) if first else ""; rest = body[len(head):]
    rest2, k = pat_ppr.subn("", rest); n += k
    return "<a:p>" + head + rest2 + "</a:p>"
for it in zin.infolist():
    data = zin.read(it.filename)
    if re.match(r"ppt/slides/slide\d+\.xml$", it.filename):
        data = pat_p.sub(fix, data.decode("utf-8")).encode("utf-8")
    zout.writestr(it, data)
zout.close(); shutil.move(tmp, src); print("removed stray pPr:", n)
