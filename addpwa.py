# Adds the install/offline bits to the built pages. Run after regenerating index.html or dco.html.
import re, sys
HEAD = '<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#0E1412"><link rel="icon" href="icons/icon-192.png"><link rel="apple-touch-icon" href="icons/icon-192.png">'
REG = '<script>if("serviceWorker" in navigator&&location.protocol==="https:"&&location.hostname!=="localhost"){navigator.serviceWorker.register("sw.js").catch(function(){})}</script>'
for f in ["index.html", "dco.html"]:
    s = open(f).read()
    if 'rel="manifest"' not in s:
        s = s.replace("</head>", HEAD + "</head>", 1)
    # Insert before the LAST </body>: page code can contain "</body>" inside strings
    # (e.g. a simulated web page), and a <script> tag there would cut the code off.
    if REG not in s:
        i = s.rfind("</body>")
        s = s[:i] + REG + s[i:]
    open(f, "w").write(s)
print("pwa ok")
