import sys; from PIL import Image
out,cell,*fs=sys.argv[1:]; cw,ch=map(int,cell.split("x"))
cols=max(1,1800//cw); rows=(len(fs)+cols-1)//cols
c=Image.new("RGB",(cols*(cw+8),rows*(ch+8)),"#c8c8c8")
for k,f in enumerate(fs):
    i=Image.open(f).convert("RGBA"); bg=Image.new("RGB",i.size,"white"); bg.paste(i,mask=i.split()[3]); bg.thumbnail((cw,ch))
    c.paste(bg,((k%cols)*(cw+8),(k//cols)*(ch+8)))
c.save(out,quality=88)
