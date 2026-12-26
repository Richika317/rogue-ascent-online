import math
try: import cairocffi as c
except ImportError:
    import subprocess;subprocess.run('pip install --break-system-packages cairocffi -q',shell=True);import cairocffi as c
def star(x,X,Y,R,r):
    for i in range(8):
        a=i*math.pi/4-math.pi/2;q=R if i%2==0 else r;(x.line_to if i else x.move_to)(X+math.cos(a)*q,Y+math.sin(a)*q)
    x.close_path()
def icon(n,path,mask=False,rnd=True):
    s=c.ImageSurface(c.FORMAT_ARGB32,n,n);x=c.Context(s);x.scale(n/512,n/512)
    if mask or not rnd:x.rectangle(0,0,512,512)
    else:
        r=104;x.new_sub_path();[x.arc(a,b,r,t*math.pi/2,(t+1)*math.pi/2) for a,b,t in((512-r,r,3),(512-r,512-r,0),(r,512-r,1),(r,r,2))];x.close_path()
    g=c.RadialGradient(256,200,20,256,280,380)
    for o,q in((0,(.52,.36,.86)),(.5,(.27,.17,.55)),(1,(.09,.06,.24))):g.add_color_stop_rgb(o,*q)
    x.set_source(g);x.fill()
    k=.8 if mask else 1;x.translate(256,256);x.scale(k,k);x.translate(-256,-256)
    # 小さい星
    for X,Y,R,a in((104,130,15,.9),(410,112,11,.8),(92,360,10,.7),(424,330,14,.85),(330,86,8,.7),(170,430,9,.6)):
        star(x,X,Y,R,R*.24);x.set_source_rgba(1,.95,.8,a);x.fill()
    # 金の輪
    def gold():
        g=c.LinearGradient(90,70,420,450)
        for o,q in((0,(1,.95,.7)),(.4,(.93,.7,.3)),(.7,(.62,.4,.12)),(1,(1,.86,.5))):g.add_color_stop_rgb(o,*q)
        return g
    x.arc(256,256,190,0,7);x.set_line_width(26);x.set_source_rgba(.05,.03,.16,.75);x.stroke();x.arc(256,256,190,0,7);x.set_line_width(13);x.set_source(gold());x.stroke();x.arc(256,256,174,0,7);x.set_line_width(3);x.stroke()
    for i in range(4):
        a=i*math.pi/2;star(x,256+math.cos(a)*190,256+math.sin(a)*190,32,10);x.set_source_rgb(.09,.05,.22);x.set_line_width(12);x.stroke_preserve();x.set_source(gold());x.fill()
    # 月（3回：影・ふち・中身）
    def moon():
        x.new_path();x.arc(236,262,122,math.radians(48),math.radians(300));x.arc_negative(290,232,104,math.radians(286),math.radians(66));x.close_path()
    moon();x.set_line_join(c.LINE_JOIN_ROUND);x.set_line_width(30);x.set_source_rgb(.09,.12,.4);x.stroke();moon();x.set_line_width(12);x.set_source_rgb(.35,.6,1);x.stroke()
    moon();g=c.LinearGradient(140,140,300,390);g.add_color_stop_rgb(0,1,1,1);g.add_color_stop_rgb(1,.68,.85,1);x.set_source(g);x.fill()
    # 剣のような大きな星
    star(x,318,226,92,17);x.set_line_width(24);x.set_source_rgb(.2,.08,.3);x.stroke_preserve();x.set_line_width(9);x.set_source_rgb(1,.7,.2);x.stroke_preserve();g=c.RadialGradient(318,226,4,318,226,80);g.add_color_stop_rgb(0,1,1,1);g.add_color_stop_rgb(1,1,.86,.45);x.set_source(g);x.fill()
    s.write_to_png(path)
O='/home/claude/ra-online/app/'
icon(192,O+'icon-192.png');icon(512,O+'icon-512.png');icon(512,O+'icon-mask.png',True);icon(180,O+'icon-180.png',True)
