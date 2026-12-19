import re, pathlib, sys
root=pathlib.Path.home()/"workspace/wedding-film-studio"
html=(root/"index.html").read_text(encoding="utf-8")
fails=[]
def check(name,cond):
    print(("PASS " if cond else "FAIL ")+name)
    if not cond: fails.append(name)
check("10 templates", html.count('id:"')>=10 and all(x in html for x in ["childhood","threelives","timeline","chinese","church","travel","parents","friends","proposal","sameday"]))
check("8 styles", all(x in html for x in ["korean","cinema","film","forest","luxury","anime","oil"]))
check("openverse api", "api.openverse.org/v1/" in html and "license_type=commercial" in html)
check("pixabay api", "pixabay.com/api/videos/" in html)
check("pexels api", "api.pexels.com" in html)
check("mediarecorder export", "MediaRecorder" in html and "captureStream" in html)
check("poster png", "toBlob" in html and "1240x1748" in html)
check("srt export", "exportSrt" in html)
check("10 key slots", "keyCount" in html and "最多 10" in html)
check("no ads anywhere", "churchMode" in html and "adTitle" not in html and "optPaid" not in html and "updateAd" not in html)
# i18n parity: keys per language block
blocks=re.split(r'"zh-Hant":\{|"zh-Hans":\{|"en":\{',html)
def keys(b):
    seg=b.split("}};")[0]; return set(re.findall(r'(\w+):"',seg))|set(re.findall(r'(\w+):b=>',seg))
k=[keys(blocks[i]) for i in (1,2,3)]
check("i18n parity hant=hans", k[0]==k[1])
check("i18n parity hant=en", k[0]==k[2])
if k[0]!=k[1]: print(" diff hans",k[0]^k[1])
if k[0]!=k[2]: print(" diff en",k[0]^k[2])
# data-i18n keys exist
used=set(re.findall(r'data-i18n="(\w+)"',html))
check("all data-i18n defined", used<=k[0])
if not used<=k[0]: print(" missing",used-k[0])
# no secrets / fake ad id
check("no api key pattern", not re.search(r'sk-[A-Za-z0-9]{20,}',html))
check("no adsense id", "ca-pub-" not in html)
check("icons exist", all((root/f"icons/icon-{s}.png").exists() for s in [512,192,180,64,32]) and (root/"icons/icon.svg").exists())
check("docs exist", (root/"docs/產品比較.md").exists() and (root/"README.md").exists() and (root/"VERSION").read_text().strip()=="1.2.0")
check("exif sort", "exifDate" in html and "sortAssetsByDate" in html and "assignByDate" in html)
check("dup lowres warn", "fileSig" in html and "lowRes" in html)
check("privacy gate", "cleanExif" in html and "aiLabel" in html and "私隱版權把關" in html)
check("license mit", (root/"LICENSE").exists() and "MIT License" in (root/"LICENSE").read_text())
check("scene keywords stock", "sceneKeywords" in html and "matchStock" in html and "KEYWORD_RULES" in html)
check("coverr guide", "coverr" in html and "Coverr" in html)
check("edge tts pack", "zh-HK-HiuMaanNeural" in html and "ttsPack" in html and "importNarration" in html)
check("subtitle align", "alignSegments" in html and "exportAlignedSrt" in html)
check("batch export", "exportBatch" in html and "wedfilm-batch-9x16-reels.png" in html)
check("preset combos", "COMBOS" in html and "applyCombo" in html and all(x in html for x in ["教堂婚禮一鍵","中式囍慶一鍵","旅拍電影一鍵","Reels 直版一鍵"]))
check("subtitle style", "subStyle" in html and "subBg" in html)
check("version 1.2.0", "v1.2.0" in html and 'APP_VERSION="1.2.0"' in html)
print("FAILURES:",fails)
sys.exit(1 if fails else 0)
