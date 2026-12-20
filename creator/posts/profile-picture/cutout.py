"""Shared photo cut-out for the Instagram pieces (profile pictures and carousels).
Source: dp/photo.jpg (1500 x 2000) + dp/mask.png (made by dp/make_mask.swift with Apple Vision subject lifting).
Safe crops, in photo pixels: nothing right of x = 1104 (a dark glass hides her elbow) and nothing below y = 1380 (the table).
Either let the canvas edge crop there (person) or use the circle with centre (620, 900), radius 480 (person_circle).
Keep her head at well under half the frame: she dislikes her face looking enlarged."""
W, H = 1080, 1350
DP = "../dp/"
HONEY, CREAM, WHITE = "#F3B146", "#FBF6EA", "#FFFFFF"

def setup(w, h, dp_path):
    global W, H, DP
    W, H, DP = w, h, dp_path

def fr():
    return 'filterUnits="userSpaceOnUse" x="-90" y="-90" width="%d" height="%d" color-interpolation-filters="sRGB"' % (W + 180, H + 180)

ERASE = ("M920,1250 L1010,1250 L1010,1302 L985,1308 L960,1313 L940,1318 L919,1321 Z "            # chair seen between arm and dress
         "M1012,972 L1020,984 L1040,1003 L1060,1027 L1080,1049 L1100,1070 L1126,1091 L1126,972 Z")  # dark slivers above the arm
HOLE = "M900,1200 L990,1120 L1100,1235 L1110,1330 L900,1335 Z"   # the gap between her arm and body: ground colour, no white rim inside it
PRE = ('<feMorphology in="SourceAlpha" operator="erode" radius="2" result="er"/><feGaussianBlur in="er" stdDeviation="1.1" result="erb"/>'
       '<feComponentTransfer in="erb" result="clean"><feFuncA type="linear" slope="4" intercept="-1.5"/></feComponentTransfer>')

def person_defs(rim=10):
    return ('<mask id="pm" maskUnits="userSpaceOnUse" x="0" y="0" width="1500" height="2000" style="mask-type:luminance">'
            '<image href="%smask.png" width="1500" height="2000"/><path d="%s" fill="#000"/></mask>'
            '<filter id="blur2"><feGaussianBlur stdDeviation="2.2"/></filter>'
            '<filter id="rim" %s>%s'
            '<feMorphology in="clean" operator="dilate" radius="%d" result="big"/><feGaussianBlur in="big" stdDeviation="2.4" result="soft"/>'
            '<feComponentTransfer in="soft" result="edge"><feFuncA type="linear" slope="7" intercept="-3"/></feComponentTransfer>'
            '<feFlood flood-color="#fff"/><feComposite in2="edge" operator="in" result="rim"/>'
            '<feGaussianBlur in="edge" stdDeviation="9" result="sh0"/><feOffset in="sh0" dy="8" result="sh1"/><feFlood flood-color="#5A3A00" flood-opacity=".28"/><feComposite in2="sh1" operator="in" result="shadow"/>'
            '<feMerge><feMergeNode in="shadow"/><feMergeNode in="rim"/></feMerge></filter>'
            '<filter id="body" %s>%s<feComposite in="SourceGraphic" in2="clean" operator="in"/></filter>' % (DP, ERASE, fr(), PRE, rim, fr(), PRE))

def person_img(tx, ty, scale):
    return ('<g transform="translate(%.2f,%.2f) scale(%.4f)"><g mask="url(#pm)">'
            '<image href="%sphoto.jpg" width="1500" height="2000" style="filter:saturate(.94) brightness(1.02)"/>'
            '<ellipse cx="528" cy="860" rx="10" ry="48" fill="#0B0B0E" filter="url(#blur2)"/>'     # a blue book showing through her hair
            '</g></g>' % (tx, ty, scale, DP))

def person(scale=0.8, right=1104, bottom=1380, ground=HONEY, rim=10):
    """Photo cut-out as a sticker. The slide's right and bottom edges do the cropping, so no arm ends in a cut."""
    tx, ty = W - right * scale, H - bottom * scale
    img = person_img(tx, ty, scale)
    return ('<svg class="abs" style="left:0;top:0" xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>%s</defs>'
            '<g filter="url(#rim)">%s</g><path transform="translate(%.2f,%.2f) scale(%.4f)" d="%s" fill="%s"/><g filter="url(#body)">%s</g></svg>'
            % (W, H, W, H, person_defs(rim), img, tx, ty, scale, HOLE, ground, img))

def person_circle(cx, cy, r, fill=CREAM, ring=WHITE, ringw=14, pc=(620, 900), pr=480, shadow=True):
    """Round version: the circle (centre pc, radius pr in photo pixels) is chosen so its edge hides the table and the dark glass."""
    scale = r / float(pr); tx, ty = cx - pc[0] * scale, cy - pc[1] * scale
    return ('<svg class="abs" style="left:0;top:0" xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>%s'
            '<clipPath id="cc"><circle cx="%s" cy="%s" r="%s"/></clipPath>'
            '<filter id="csh" x="-20%%" y="-20%%" width="140%%" height="140%%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#5A3A00" flood-opacity=".3"/></filter></defs>'
            '<circle cx="%s" cy="%s" r="%s" fill="%s" %s/><circle cx="%s" cy="%s" r="%s" fill="%s"/>'
            '<g clip-path="url(#cc)"><g filter="url(#body)">%s</g></g>'
            '<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="%s"/></svg>'
            % (W, H, W, H, person_defs(), cx, cy, r, cx, cy, r + ringw / 2.0, ring, 'filter="url(#csh)"' if shadow else '', cx, cy, r, fill, person_img(tx, ty, scale), cx, cy, r, ring, ringw))


