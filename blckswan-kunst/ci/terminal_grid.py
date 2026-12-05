"""Fixed-cell, font-independent Unicode block and braille renderer.

No wrapping, no inter-cell gutters, no antialiasing of block boundaries.
Original text is never rewritten; tabs are expanded only for display.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

CELL_W, CELL_H, PAD = 8, 16, 16
COLORS = ["#09090a", "#434343", "#7d7c79", "#b7b5b1", "#f2f0eb"]
PALETTE = [int(c[i:i+2], 16) for c in COLORS for i in (1,3,5)]
BOX = {"╒":(0,2,0,1), "╓":(0,1,0,2), "╙":(2,1,0,0),
       "╜":(2,0,1,0), "╢":(2,0,1,2), "╣":(2,0,2,2),
       "╥":(0,1,1,2), "╦":(0,2,2,2), "╫":(2,1,1,2), "╬":(2,2,2,2)}
FONT = ImageFont.truetype("DejaVuSansMono.ttf", 14)
def cell(ch):
    im = Image.new("P", (CELL_W,CELL_H), 0)
    im.putpalette(PALETTE + [0]*(768-len(PALETTE)))
    d=ImageDraw.Draw(im)
    if ch == " ": return im
    if ch in "░▒▓":
        d.rectangle((0,0,7,15), fill="░▒▓".index(ch)+1)
    elif ch in "█▀▄▌▐":
        d.rectangle({"█":(0,0,7,15),"▀":(0,0,7,7),"▄":(0,8,7,15),
                     "▌":(0,0,3,15),"▐":(4,0,7,15)}[ch],fill=4)
    elif ch in BOX:
        up,right,left,down=BOX[ch]
        for y in range(16):
            for x in range(8):
                v=lambda n: x in ((2,5) if n==2 else (3,4) if n==1 else ())
                h=lambda n: y in ((5,10) if n==2 else (7,8) if n==1 else ())
                if (y<=10 and v(up)) or (y>=5 and v(down)) or (x<=5 and h(left)) or (x>=2 and h(right)):
                    im.putpixel((x,y),4)
    elif 0x2800 <= ord(ch) <= 0x28ff:
        dots=ord(ch)-0x2800
        for bit,(x,y) in enumerate(((1,1),(1,5),(1,9),(5,1),(5,5),(5,9),(1,13),(5,13))):
            if dots&(1<<bit): d.rectangle((x,y,x+1,y+1),fill=4)
    else:
        mask=Image.new("1",(8,16))
        ImageDraw.Draw(mask).text((0,12),ch,font=FONT,fill=1,anchor="ls")
        im.paste(4,(0,0,8,16),mask)
    return im
def render_grid(art):
    lines=[s.expandtabs(4).rstrip() for s in art.replace("\r\n","\n").rstrip("\n").split("\n")]
    width=max(1,max(map(len,lines)))*CELL_W+2*PAD
    height=len(lines)*CELL_H+2*PAD
    assert width*height<25_000_000, (width,height)
    im=Image.new("P",(width,height),0)
    im.putpalette(PALETTE+[0]*(768-len(PALETTE)))
    glyphs={}
    for row,line in enumerate(lines):
        for col,ch in enumerate(line):
            if ch==" ": continue
            if ch not in glyphs: glyphs[ch]=cell(ch)
            im.paste(glyphs[ch],(PAD+col*CELL_W,PAD+row*CELL_H))
    return im
def write_svg(im, path):
    # Horizontal pixel runs become solid path segments. No font or text layout in SVG.
    from xml.sax.saxutils import escape
    im=im.convert("RGB")
    lookup={tuple(PALETTE[i:i+3]):i//3 for i in range(0,len(PALETTE),3)}
    paths=[[] for _ in COLORS]
    width,height=im.size
    pixels=im.load()
    for y in range(height):
        x=0
        while x<width:
            c=pixels[x,y]; end=x+1
            while end<width and pixels[end,y]==c: end+=1
            n=lookup[c]
            if n: paths[n].append(f"M{x} {y}h{end-x}v1h-{end-x}z")
            x=end
    shapes="".join(f'<path fill="{COLORS[i]}" d="{"".join(segments)}"/>' for i,segments in enumerate(paths) if i and segments)
    path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" shape-rendering="crispEdges"><title>{escape(path.stem)}</title><rect width="{width}" height="{height}" fill="{COLORS[0]}"/>{shapes}</svg>\n',encoding="utf-8")
