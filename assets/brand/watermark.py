from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
import qrcode
SRC=["/mnt/user-data/uploads/1a3e8938-image.jpg","/mnt/user-data/uploads/c31877d9-image.jpg","/mnt/user-data/uploads/8ef61d7a-image.jpg"]
HEAD=Image.open("assets/brand/watermark-headshot.png").convert("RGB")
LOGO=Image.open("assets/brand/watermark-aeroestate-logo.png").convert("RGBA")
BOLD="/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf"
import glob
REG=(glob.glob("/usr/share/fonts/truetype/google-fonts/Poppins-Regular.ttf") or [BOLD])[0]
SEMI=(glob.glob("/usr/share/fonts/truetype/google-fonts/Poppins-SemiBold.ttf") or [BOLD])[0]
URL="https://anjeleenpatena-coder.github.io/#listings"
NAVY=(15,34,64); CORAL=(240,112,90); WHITE=(255,255,255); FB=(24,119,242)
q=qrcode.QRCode(border=1,error_correction=qrcode.constants.ERROR_CORRECT_M); q.add_data(URL); q.make(fit=True)
QR=q.make_image(fill_color=(15,34,64),back_color="white").convert("RGB")
cx,cy,r=512,430,330
face=HEAD.crop((cx-r,cy-r,cx+r,cy+r))
def disc(D):
    m=Image.new("L",(D*4,D*4),0); ImageDraw.Draw(m).ellipse((0,0,D*4-1,D*4-1),fill=255); return m.resize((D,D),Image.LANCZOS)
def circle(img,d,b):
    img=img.resize((d,d),Image.LANCZOS); D=d+2*b; out=Image.new("RGBA",(D,D),(0,0,0,0))
    out.paste(Image.new("RGBA",(D,D),WHITE+(255,)),(0,0),disc(D)); out.paste(img,(b,b),disc(d)); return out
def fb_icon(s):
    ic=Image.new("RGBA",(s*4,s*4),(0,0,0,0)); d=ImageDraw.Draw(ic); d.ellipse((0,0,s*4-1,s*4-1),fill=FB)
    f=ImageFont.truetype(BOLD,int(s*3.1)); d.text((s*2.15,s*2.35),"f",font=f,fill=WHITE,anchor="mm"); return ic.resize((s,s),Image.LANCZOS)
for i,f in enumerate(SRC,1):
    im=ImageOps.exif_transpose(Image.open(f)).convert("RGB"); W,H=im.size; u=min(W,H)/100
    base=im.convert("RGBA"); gh=int(u*30)
    g=Image.new("RGBA",(W,gh),(0,0,0,0)); gd=ImageDraw.Draw(g)
    for y in range(gh): gd.line([(0,y),(W,y)],fill=NAVY+(int(238*min(1,max(0,(y-u*3)/(gh*0.42)))),))
    base.alpha_composite(g,(0,H-gh)); d=ImageDraw.Draw(base)
    d.rectangle((0,H-int(u*0.9),W,H),fill=CORAL)
    # QR card bottom-right
    qs=int(u*17); qr=QR.resize((qs,qs),Image.NEAREST); pad=int(u*1.1); lab=int(u*5.4)
    card=Image.new("RGBA",(qs+2*pad,qs+2*pad+lab),(0,0,0,0)); cd=ImageDraw.Draw(card)
    cd.rounded_rectangle((0,0,card.width-1,card.height-1),radius=int(u*1.5),fill=WHITE)
    card.paste(qr,(pad,pad)); fl=ImageFont.truetype(SEMI,int(u*1.75))
    cd.text((card.width/2,qs+pad+lab*0.28),"Scan to view",font=fl,fill=NAVY,anchor="mm")
    cd.text((card.width/2,qs+pad+lab*0.66),"more listings",font=fl,fill=NAVY,anchor="mm")
    qx=W-card.width-int(u*3); qy=H-card.height-int(u*3)
    sh=Image.new("RGBA",card.size,(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((0,0,card.width-1,card.height-1),radius=int(u*1.5),fill=(0,0,0,120)); sh=sh.filter(ImageFilter.GaussianBlur(u))
    base.alpha_composite(sh,(qx+int(u*.4),qy+int(u*.6))); base.alpha_composite(card,(qx,qy))
    # headshot
    hs=circle(face,int(u*19),max(3,int(u*0.7))); hx=int(u*3); hy=H-hs.size[1]-int(u*4)
    sh=Image.new("RGBA",hs.size,(0,0,0,0)); ImageDraw.Draw(sh).ellipse((0,0,hs.size[0]-1,hs.size[1]-1),fill=(0,0,0,110)); sh=sh.filter(ImageFilter.GaussianBlur(u))
    base.alpha_composite(sh,(hx+int(u*.4),hy+int(u*.6))); base.alpha_composite(hs,(hx,hy))
    # text, sized to fit between headshot and QR
    tx=hx+hs.size[0]+int(u*2.2); maxw=qx-tx-int(u*2)
    k=1.0
    while True:
        fn=ImageFont.truetype(BOLD,int(u*5.4*k)); ft=ImageFont.truetype(REG,int(u*3.3*k)); fp=ImageFont.truetype(SEMI,int(u*3.1*k))
        icn=int(u*3.6*k); fbw=icn+int(u*1.2)+d.textlength("Welcome Home-Rizal PH",font=fp)
        if max(d.textlength("Anjeleen Pateña",font=fn),fbw)<=maxw or k<0.6: break
        k-=0.04
    ty=hy+int(u*1.5)
    d.text((tx,ty),"Anjeleen Pateña",font=fn,fill=WHITE)
    ty2=ty+int(u*6.6*k); d.text((tx,ty2),"Real Estate Salesperson",font=ft,fill=(255,214,200))
    ty3=ty2+int(u*5.4*k); base.alpha_composite(fb_icon(icn),(tx,ty3)); d=ImageDraw.Draw(base)
    d.text((tx+icn+int(u*1.2),ty3+icn/2),"Welcome Home-Rizal PH",font=fp,fill=WHITE,anchor="lm")
    # logo top-right badge
    lh=int(u*13); lg=LOGO.resize((int(LOGO.width*lh/LOGO.height),lh),Image.LANCZOS)
    pd=Image.new("RGBA",(lg.width+int(u*2.4),lg.height+int(u*2.4)),(0,0,0,0))
    ImageDraw.Draw(pd).rounded_rectangle((0,0,pd.width-1,pd.height-1),radius=int(u*1.6),fill=NAVY+(185,))
    pd.alpha_composite(lg,(int(u*1.2),int(u*1.2))); base.alpha_composite(pd,(W-pd.width-int(u*2.5),int(u*2.5)))
    out=f"New Fields 2 Amber Duplex 0{i}.jpg"; base.convert("RGB").save(out,quality=90,optimize=True); print(out,round(k,2))
