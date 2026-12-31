from pathlib import Path
import math, unicodedata, sys
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib.removeOverlaps import removeOverlaps
OUT=Path(sys.argv[1])
# Custom centerline drawings. 1000 UPM, cap 710, x-height 540.
# The original drawings are normalized to a slender 535-unit advance.
raw="""A|M92 0 L275 710 L325 710 L508 0 M157 253 H443
B|M126 0 V710 H304 C433 710 475 645 475 539 C475 440 421 372 310 369 H126 M310 369 C448 369 502 307 502 184 C502 61 438 0 304 0 H126
C|M492 596 C463 675 403 714 303 714 C167 714 104 616 104 475 V235 C104 94 167 -4 303 -4 C403 -4 463 35 492 114
D|M126 0 V710 H276 C427 710 497 624 497 475 V235 C497 86 427 0 276 0 Z
E|M494 710 H126 V0 H494 M126 366 H437
F|M126 0 V710 H494 M126 366 H437
G|M497 594 C460 680 397 714 301 714 C162 714 105 615 105 467 V240 C105 87 173 -4 308 -4 C434 -4 496 75 496 207 V326 H324
H|M126 0 V710 M474 0 V710 M126 366 H474
I|M141 710 H459 M300 710 V0 M141 0 H459
J|M178 710 H486 V214 C486 69 428 -4 297 -4 C172 -4 108 62 108 182
K|M126 0 V710 M126 312 L478 710 M246 445 L503 0
L|M126 710 V0 H507
M|M99 0 V710 H139 L300 315 L461 710 H501 V0
N|M126 0 V710 H158 L474 0 V710
O|M300 714 C160 714 103 616 103 467 V240 C103 91 160 -4 300 -4 C440 -4 497 91 497 240 V467 C497 616 440 714 300 714 Z
P|M126 0 V710 H300 C438 710 494 637 494 518 C494 398 438 327 300 327 H126
Q|M300 714 C160 714 103 616 103 467 V240 C103 91 160 -4 300 -4 C440 -4 497 91 497 240 V467 C497 616 440 714 300 714 Z M332 170 L505 -33
R|M126 0 V710 H300 C438 710 494 637 494 518 C494 398 438 327 300 327 H126 M297 327 L508 0
S|M491 600 C457 678 395 714 300 714 C178 714 111 641 111 542 C111 435 180 394 301 352 C430 307 493 258 493 151 C493 50 421 -4 299 -4 C209 -4 141 32 103 111
T|M82 710 H518 M300 710 V0
U|M116 710 V228 C116 72 180 -4 300 -4 C420 -4 484 72 484 228 V710
V|M91 710 L276 0 H324 L509 710
W|M74 710 L161 0 H209 L300 402 L391 0 H439 L526 710
X|M100 710 L500 0 M500 710 L100 0
Y|M84 710 L300 352 L516 710 M300 352 V0
Z|M113 710 H493 L107 0 H511
a|M138 436 C164 502 226 534 312 534 C429 534 475 472 475 363 V0 M475 293 H297 C181 293 119 235 119 139 C119 48 178 -4 273 -4 C369 -4 433 40 475 106
b|M126 710 V0 M126 404 C171 490 234 534 317 534 C434 534 487 452 487 339 V187 C487 77 433 -4 317 -4 C231 -4 171 42 126 115
c|M476 439 C441 502 381 534 300 534 C177 534 115 451 115 328 V202 C115 78 179 -4 300 -4 C381 -4 441 31 476 94
d|M474 710 V0 M474 404 C429 490 366 534 283 534 C166 534 113 452 113 339 V187 C113 77 167 -4 283 -4 C369 -4 429 42 474 115
e|M123 267 H481 V326 C481 457 422 534 301 534 C180 534 116 446 116 322 V200 C116 77 178 -4 304 -4 C390 -4 449 31 481 87
f|M203 0 V553 C203 651 244 710 339 710 H462 M105 521 H421
g|M474 530 V-6 C474 -123 420 -195 295 -195 C209 -195 150 -162 117 -100 M474 405 C429 490 366 534 283 534 C166 534 113 452 113 339 V187 C113 77 167 -4 283 -4 C369 -4 429 42 474 115
h|M126 710 V0 M126 397 C168 486 230 534 317 534 C435 534 474 457 474 349 V0
i|M173 530 H314 V0 M151 0 H457
j|M160 530 H375 V-41 C375 -142 334 -195 235 -195 H137
k|M126 710 V0 M126 224 L457 530 M248 337 L491 0
l|M174 710 H314 V125 C314 38 351 0 428 0 H456
m|M87 530 V0 M87 424 C120 499 163 534 222 534 C280 534 300 482 300 416 V0 M300 424 C334 499 377 534 436 534 C494 534 513 482 513 416 V0
n|M126 530 V0 M126 397 C168 486 230 534 317 534 C435 534 474 457 474 349 V0
o|M300 534 C177 534 115 449 115 322 V208 C115 81 177 -4 300 -4 C423 -4 485 81 485 208 V322 C485 449 423 534 300 534 Z
p|M126 530 V-190 M126 404 C171 490 234 534 317 534 C434 534 487 452 487 339 V187 C487 77 433 -4 317 -4 C231 -4 171 42 126 115
q|M474 530 V-190 M474 404 C429 490 366 534 283 534 C166 534 113 452 113 339 V187 C113 77 167 -4 283 -4 C369 -4 429 42 474 115
r|M146 530 V0 M146 369 C183 481 251 534 349 534 H460
s|M470 444 C432 506 379 534 298 534 C194 534 134 477 134 400 C134 315 200 291 302 257 C407 222 475 191 475 115 C475 37 406 -4 300 -4 C218 -4 159 26 119 92
t|M222 672 V142 C222 44 264 0 353 0 H454 M117 530 H457
u|M126 530 V181 C126 73 165 -4 283 -4 C370 -4 432 44 474 133 M474 530 V0
v|M109 530 L276 0 H324 L491 530
w|M81 530 L162 0 H207 L300 318 L393 0 H438 L519 530
x|M125 530 L475 0 M475 530 L125 0
y|M109 530 L291 80 H318 M491 530 L266 -80 C238 -156 201 -195 138 -195 H112
z|M133 530 H475 L125 0 H486
0|M300 714 C162 714 105 616 105 467 V240 C105 91 162 -4 300 -4 C438 -4 495 91 495 240 V467 C495 616 438 714 300 714 Z M172 130 L428 580
1|M158 552 L300 710 H326 V0 M146 0 H491
2|M109 588 C139 670 208 714 306 714 C425 714 492 647 492 534 C492 424 433 347 314 245 L111 47 V0 H508
3|M119 609 C164 678 222 714 309 714 C429 714 487 647 487 544 C487 439 420 371 310 371 H239 M310 371 C431 371 502 306 502 178 C502 63 434 -4 307 -4 C213 -4 151 31 106 105
4|M390 710 H353 L95 227 V183 H509 M390 710 V0
5|M492 710 H143 L121 370 C165 413 220 439 297 439 C432 439 495 355 495 222 C495 75 427 -4 300 -4 C215 -4 153 32 113 105
6|M474 605 C440 677 380 714 307 714 C172 714 109 615 109 466 V219 C109 73 175 -4 300 -4 C427 -4 493 78 493 222 C493 352 430 432 307 432 C212 432 151 384 109 315
7|M104 710 H497 V664 L238 0
8|M300 714 C184 714 126 650 126 546 C126 450 192 386 300 354 C408 386 474 450 474 546 C474 650 416 714 300 714 Z M300 354 C171 323 106 263 106 167 C106 57 177 -4 300 -4 C423 -4 494 57 494 167 C494 263 429 323 300 354 Z
9|M126 105 C160 33 220 -4 293 -4 C428 -4 491 95 491 244 V491 C491 637 425 714 300 714 C173 714 107 632 107 488 C107 358 170 278 293 278 C388 278 449 326 491 395"""
D=dict(line.split('|',1) for line in raw.splitlines())
D.update({'!':'M300 710 V227','?':'M113 594 C144 679 204 714 302 714 C424 714 488 649 488 542 C488 448 438 399 364 344 C315 307 300 272 300 222','.':'',',':'M309 62 L258 -125',':':'',';':'M309 62 L258 -125',"'":'M300 710 V539','"':'M219 710 V539 M381 710 V539',chr(96):'M225 710 L349 602','^':'M125 497 L300 710 L475 497','~':'M89 292 C147 377 204 378 300 315 C396 252 453 253 511 338','-':'M126 308 H474','_':'M72 -124 H528','=':'M100 393 H500 M100 225 H500','+':'M100 308 H500 M300 108 V508','/':'M109 -90 L491 780',chr(92):'M109 780 L491 -90','|':'M300 -148 V785','(':'M387 780 C250 650 212 486 212 308 C212 130 250 -34 387 -164',')':'M213 780 C350 650 388 486 388 308 C388 130 350 -34 213 -164','[':'M385 780 H216 V-164 H385',']':'M215 780 H384 V-164 H215','{':'M433 780 H365 C290 780 268 737 268 661 V434 C268 357 219 308 154 308 C219 308 268 259 268 182 V-45 C268 -121 290 -164 365 -164 H433','}':'M167 780 H235 C310 780 332 737 332 661 V434 C332 357 381 308 446 308 C381 308 332 259 332 182 V-45 C332 -121 310 -164 235 -164 H167','<':'M488 541 L112 308 L488 75','>':'M112 541 L488 308 L112 75','*':'M300 710 V389 M158 627 L442 472 M442 627 L158 472','#':'M215 710 L125 0 M475 710 L385 0 M99 466 H523 M76 241 H500','%':'M106 0 L494 710 M192 530 C135 530 110 567 110 625 C110 683 135 720 192 720 C249 720 274 683 274 625 C274 567 249 530 192 530 Z M408 -10 C351 -10 326 27 326 85 C326 143 351 180 408 180 C465 180 490 143 490 85 C490 27 465 -10 408 -10 Z','$':'M491 600 C457 678 395 714 300 714 C178 714 111 641 111 542 C111 435 180 394 301 352 C430 307 493 258 493 151 C493 50 421 -4 299 -4 C209 -4 141 32 103 111 M300 805 V685 M300 21 V-95','&':'M495 0 L189 396 C133 468 116 516 116 572 C116 659 177 714 272 714 C370 714 428 658 428 577 C428 486 359 426 230 344 C135 283 104 221 104 145 C104 53 171 -4 270 -4 C403 -4 493 152 497 284','@':'M476 429 V187 C476 106 440 79 390 79 C342 79 324 109 324 167 M324 426 V167 C324 115 286 79 235 79 C164 79 139 142 139 223 V308 C139 388 176 431 238 431 C281 431 312 401 324 369 M490 -8 C436 -80 372 -112 286 -112 C119 -112 62 33 62 232 V359 C62 569 140 675 303 675 C456 675 538 561 538 393 V236 C538 128 525 79 476 79',' ':'','–':'M83 308 H517','—':'M20 308 H580','−':'M100 308 H500','‘':'M313 710 L269 566','’':'M287 566 L331 710','“':'M213 710 L169 566 M407 710 L363 566','”':'M187 566 L231 710 M381 566 L425 710','…':'','·':'','•':'','→':'M91 308 H490 M326 477 L495 308 L326 139','←':'M509 308 H110 M274 477 L105 308 L274 139','↑':'M300 42 V570 M132 402 L300 570 L468 402','↓':'M300 570 V42 M132 210 L300 42 L468 210','×':'M133 475 L467 141 M467 475 L133 141','÷':'M100 308 H500','±':'M100 390 H500 M300 218 V562 M100 75 H500','°':'M300 733 C242 733 210 699 210 641 C210 583 242 549 300 549 C358 549 390 583 390 641 C390 699 358 733 300 733 Z','€':'M489 596 C459 678 396 714 309 714 C175 714 135 610 135 468 V240 C135 93 177 -4 309 -4 C396 -4 459 32 489 114 M83 408 H426 M83 289 H393','£':'M476 598 C453 676 400 714 313 714 C217 714 165 646 165 545 V301 C165 168 143 56 103 0 H505 M99 321 H391','¥':'M90 710 L300 352 L510 710 M300 352 V0 M119 325 H481 M119 211 H481','¢':'M476 439 C441 502 381 534 300 534 C177 534 115 451 115 328 V202 C115 78 179 -4 300 -4 C381 -4 441 31 476 94 M300 633 V-103','ß':'M138 0 V547 C138 652 182 714 285 714 C391 714 442 650 442 554 C442 476 405 432 340 397 C446 367 485 304 485 202 C485 69 429 -4 309 -4 C259 -4 222 7 192 32','ø':'M300 534 C177 534 115 449 115 322 V208 C115 81 177 -4 300 -4 C423 -4 485 81 485 208 V322 C485 449 423 534 300 534 Z M105 -34 L495 568','Ø':'M300 714 C160 714 103 616 103 467 V240 C103 91 160 -4 300 -4 C440 -4 497 91 497 240 V467 C497 616 440 714 300 714 Z M92 -34 L508 748','¡':'M300 488 V0','¿':'M487 120 C456 35 396 0 298 0 C176 0 112 65 112 172 C112 266 162 315 236 370 C285 407 300 442 300 492'})
DOTS={'i':[(314,678)],'j':[(375,678)],'.':[(300,42)],',':[(300,42)],':':[(300,42),(300,457)],';':[(300,457)],'!':[(300,42)],'?':[(300,42)],'…':[(118,42),(300,42),(482,42)],'·':[(300,308)],'•':[(300,308)],'÷':[(300,493),(300,123)],'¡':[(300,669)],'¿':[(300,669)]}
D.update({
'N':'M126 0 V710 M126 710 L474 0 M474 0 V710',
'4':'M395 710 L95 190 H510 M395 710 V0',
'@':'M493 5 C447 -58 379 -84 294 -84 C132 -84 64 50 64 238 V358 C64 554 155 667 302 667 C450 667 536 554 536 390 V246 C536 173 507 144 462 144 H425 C394 144 381 168 381 208 V433 M381 355 C352 411 320 435 271 435 C205 435 173 389 173 322 V238 C173 171 205 126 271 126 C320 126 352 159 381 209',
'B':'M126 -35 V710 H304 C433 710 475 645 475 539 C475 440 421 372 310 369 H126 M310 369 C448 369 502 307 502 184 C502 61 438 0 304 0 H126',
'M':'M99 0 V710 M99 710 L300 315 L501 710 M501 710 V0',
'W':'M74 710 L174 0 L300 402 L426 0 L526 710',
'w':'M81 530 L174 0 L300 318 L426 0 L519 530',
'V':'M91 710 L300 0 L509 710',
'v':'M109 530 L300 0 L491 530',
'‘':'M298 710 L251 588 L315 602',
'’':'M302 588 L349 710 L285 696',
'“':'M213 710 L166 588 L230 602 M407 710 L360 588 L424 602',
'”':'M193 588 L240 710 L176 696 M387 588 L434 710 L370 696',
'©':'M300 714 C150 714 66 570 66 355 C66 140 150 -4 300 -4 C450 -4 534 140 534 355 C534 570 450 714 300 714 Z M392 481 C366 521 335 542 293 542 C227 542 198 490 198 418 V292 C198 220 227 168 293 168 C335 168 366 190 392 229',
'®':'M300 714 C150 714 66 570 66 355 C66 140 150 -4 300 -4 C450 -4 534 140 534 355 C534 570 450 714 300 714 Z M211 167 V542 H303 C371 542 397 501 397 438 C397 376 371 333 303 333 H211 M302 333 L413 167',
})
D['w']='M78 530 L157 35 C166 -2 200 -3 212 34 L300 322 L388 34 C400 -3 434 -2 443 35 L522 530'
def sample(d):
    if not d:return []
    rec=RecordingPen();parse_path(d,rec)
    out=[];pts=[];cur=(0.,0.)
    def emit(cl=False):
        nonlocal pts
        if len(pts)>1:out.append((pts,cl))
        pts=[]
    for op,v in rec.value:
        if op=='moveTo':emit();cur=v[0];pts=[cur]
        elif op=='lineTo':cur=v[0];pts.append(cur)
        elif op=='curveTo':
            a=cur;b,c,e=v
            n=max(10,int(sum(math.dist(x,y) for x,y in zip((a,b,c),(b,c,e)))/12))
            for i in range(1,n+1):
                t=i/n;s=1-t;pts.append(tuple(s**3*a[k]+3*s*s*t*b[k]+3*s*t*t*c[k]+t**3*e[k] for k in (0,1)))
            cur=e
        elif op=='closePath':
            if math.dist(pts[0],pts[-1])<.01:pts.pop()
            emit(True)
        elif op=='endPath':emit()
    emit();return out
def area(p):return sum(x*y2-x2*y for (x,y),(x2,y2) in zip(p,p[1:]+p[:1]))/2
def contour(pen,p,cw=True):
    q=[]
    for x,y in p:
        pt=(round(x*575/600),round(y+39))
        if not q or pt!=q[-1]:q.append(pt)
    if len(q)>2 and q[0]==q[-1]:q.pop()
    if len(q)<3:return
    if (area(q)<0)!=cw:q.reverse()
    pen.moveTo(q[0])
    for pt in q[1:]:pen.lineTo(pt)
    pen.closePath()
def norm(a,b):
    x,y=b[0]-a[0],b[1]-a[1];l=math.hypot(x,y)
    return (-y/l,x/l) if l else (0,0)
def stroke(pen,pts,closed,width=88):
    pts=[p for i,p in enumerate(pts) if i==0 or math.dist(p,pts[i-1])>.001]
    if len(pts)<2:return
    n=len(pts);normals=[norm(pts[i],pts[(i+1)%n]) for i in range(n if closed else n-1)];sides=[[],[]]
    for i,p in enumerate(pts):
        a=normals[i-1] if i or closed else normals[0];b=normals[i%n] if i<n-1 or closed else normals[-1]
        v=(a[0]+b[0],a[1]+b[1]);l=math.hypot(*v)
        if l<.00001:v=b;l=1
        v=(v[0]/l,v[1]/l);m=min(1.65,1/max(.0001,v[0]*b[0]+v[1]*b[1]))
        for side,sign in zip(sides,(1,-1)):side.append((p[0]+sign*v[0]*width*.5*m,p[1]+sign*v[1]*width*.455*m))
    if closed:
        a,b=sorted(sides,key=lambda p:abs(area(p)),reverse=True);contour(pen,a,True);contour(pen,b,False)
    else:contour(pen,sides[0]+list(reversed(sides[1])),True)
def box(pen,x,y,r=43):
    c=10;contour(pen,[(x-r+c,y-r),(x+r-c,y-r),(x+r,y-r+c),(x+r,y+r-c),(x+r-c,y+r),(x-r+c,y+r),(x-r,y+r-c),(x-r,y-r+c)])
def align_ends(pts,closed):
    if closed or len(pts)<2:return pts
    pts=list(pts)
    for i,j in ((0,1),(-1,-2)):
        x,y=pts[i];xx,yy=pts[j];dx=x-xx;dy=y-yy
        if abs(dy)<max(1,abs(dx)*.75):continue
        target=-39 if y==0 and dy<0 else y+38 if y in (530,710) and dy>0 else None
        if target is not None:pts[i]=(x+dx*(target-y)/dy,target)
    return pts
# Hand-built closed contours for joins requiring exact geometry.
EXPLICIT={
'N':[([(90,-39),(170,-39),(170,580),(430,-39),(510,-39),(510,748),(430,748),(430,130),(170,748),(90,748)],True)],
'M':[([(72,-39),(150,-39),(150,570),(264,285),(336,285),(450,570),(450,-39),(528,-39),(528,748),(447,748),(300,379),(153,748),(72,748)],True)],
'V':[([(55,748),(142,748),(300,97),(458,748),(545,748),(346,-39),(254,-39)],True)],
'v':[([(70,568),(157,568),(300,90),(443,568),(530,568),(346,-39),(254,-39)],True)],
'W':[([(24,748),(93,748),(145,116),(175,116),(272,552),(328,552),(425,116),(455,116),(507,748),(576,748),(484,-39),(409,-39),(314,361),(286,361),(191,-39),(116,-39)],True)],
'w':[([(30,568),(104,568),(145,100),(176,100),(271,386),(329,386),(424,100),(455,100),(496,568),(570,568),(485,-39),(414,-39),(314,226),(286,226),(186,-39),(115,-39)],True)],

'4':[([(354,748),(434,748),(434,230),(517,230),(517,152),(434,152),(434,-39),(354,-39),(354,152),(82,152),(82,226)],True), ([(354,570),(164,230),(354,230)],False)],
'‘':[([(271,572),(351,572),(351,656),(306,656),(338,727),(295,745),(251,656),(251,572)],True)],
'’':[([(249,745),(329,745),(349,661),(305,572),(262,590),(294,661),(249,661)],True)],
}
EXPLICIT['“']=[([(x+dx,y) for x,y in EXPLICIT['‘'][0][0]],True) for dx in (-97,97)]
EXPLICIT['”']=[([(x+dx,y) for x,y in EXPLICIT['’'][0][0]],True) for dx in (-97,97)]
def draw(pen,char,dots=True):
    if char=='0':
        for pts,cl in sample('M300 714 C162 714 105 616 105 467 V240 C105 91 162 -4 300 -4 C438 -4 495 91 495 240 V467 C495 616 438 714 300 714 Z'):stroke(pen,pts,cl,88)
        for pts,cl in sample('M300 411 C269 411 244 386 244 355 C244 324 269 299 300 299 C331 299 356 324 356 355 C356 386 331 411 300 411 Z'):contour(pen,pts,True)
        return
    if char=='5':
        for pts,cl in sample('M100 748 H500 V668 H180 V443 C210 469 251 478 300 478 C450 478 535 382 535 219 C535 56 447 -39 300 -39 C198 -39 120 7 83 94 L151 135 C185 76 235 42 300 42 C406 42 455 111 455 219 C455 336 405 399 300 399 C247 399 206 379 169 346 H100 Z'):contour(pen,pts,True)
        return
    if char=='y':
        for pts,closed in sample('M68 568 L150 568 L282 145 L312 145 L447 568 L532 568 L289 -85 C255 -175 205 -235 116 -235 H88 V-155 H116 C161 -155 189 -134 209 -78 L252 45 L245 70 Z'):contour(pen,pts,True)
        return
    if char in EXPLICIT:
        for points,winding in EXPLICIT[char]:contour(pen,points,winding)
        return
    for pts,cl in sample(D[char]):
        if char.isalnum() and char not in 'WwVvYy':pts=align_ends(pts,cl)
        stroke(pen,pts,cl,62 if char in '@©®' else 77 if char=='w' else 88)
    if dots:
        for x,y in DOTS.get(char,[]):box(pen,x,y,65 if char=='•' else 43)
marks={'\u0300':'M225 0 L348 -110','\u0301':'M252 -110 L375 0','\u0302':'M174 -110 L300 0 L426 -110','\u0303':'M155 -56 C199 5 241 7 300 -42 C359 -91 401 -89 445 -28','\u0304':'M162 -51 H438','\u0306':'M180 0 C192 -91 244 -113 300 -113 C356 -113 408 -91 420 0','\u030c':'M174 0 L300 -110 L426 0','\u0327':'M300 -18 L265 -77 C332 -61 370 -94 352 -139 C339 -170 302 -181 247 -165','\u0328':'M330 -10 C257 -75 251 -142 323 -157 H381','\u030b':'M168 -110 L270 0 M330 -110 L432 0'}
def build(c):
    p=TTGlyphPen(None)
    if c=='\u00a0':return p.glyph()
    if c=='ı':draw(p,'i',dots=False)
    elif c in D:draw(p,c)
    else:
        a=unicodedata.normalize('NFD',c)
        if len(a)<2 or a[0] not in D:return None
        b=a[0]; draw(p,b,dots=not(b in 'ij' and a[1] not in '\u0327\u0328'));high=917 if b.isupper() or b in 'hldtfk' else 773
        for m in a[1:]:
            if m==chr(0x30c) and b in 'dlt':
                for pts,cl in sample('M565 748 L535 646' if b=='d' else 'M475 748 L439 646'):stroke(p,pts,cl,47)
                continue
            if m==chr(0x327) and b=='g':
                for pts,cl in sample('M278 775 L320 665'):stroke(p,pts,cl,62)
                continue
            if m in marks:
                dy=0 if m in '\u0327\u0328' else high
                for pts,cl in sample(marks[m]):stroke(p,[(x,y+dy) for x,y in pts],cl,62)
            elif m=='\u0308':box(p,218,high-49,34);box(p,382,high-49,34)
            elif m=='\u0307':box(p,300,high-49,34)
            elif m=='\u030a':
                for pts,cl in sample('M300 15 C242 15 220 -17 220 -65 C220 -113 242 -145 300 -145 C358 -145 380 -113 380 -65 C380 -17 358 15 300 15 Z'):stroke(p,[(x,y+high) for x,y in pts],cl,43)
            else:return None
    g=p.glyph()
    if g.numberOfContours>1:g.flags[0]|=0x40
    return g
p=TTGlyphPen(None);contour(p,[(85,-30),(515,-30),(515,750),(85,750)]);contour(p,[(155,40),(155,680),(445,680),(445,40)],False)
glyphs={'.notdef':p.glyph()};cmap={}
for c in sorted(set(chr(i) for i in range(32,127))|set(D)|{chr(i) for i in range(0xa0,0x180)}):
    g=build(c)
    if g is None:continue
    name='space' if c==' ' else 'uni%04X'%ord(c);glyphs[name]=g;cmap[ord(c)]=name
fb=FontBuilder(1000,isTTF=True);fb.setupGlyphOrder(list(glyphs));fb.setupCharacterMap(cmap);fb.setupGlyf(glyphs)
metrics={}
for name,g in glyphs.items():
    g.recalcBounds(fb.font['glyf']);metrics[name]=(575,getattr(g,'xMin',0))
fb.setupHorizontalMetrics(metrics);fb.setupHorizontalHeader(ascent=1030,descent=-260,lineGap=0)
fb.setupNameTable({'familyName':'Paredez Mono','styleName':'Regular','uniqueFontIdentifier':'ParedezMono-Regular-0.010','fullName':'Paredez Mono Regular','psName':'ParedezMono-Regular','version':'Version 0.010','copyright':'Copyright 2026 Ad Paredez. Original outlines created for Ad Paredez.','designer':'Ad Paredez'})
fb.setupOS2(version=4,sTypoAscender=1030,sTypoDescender=-260,sTypoLineGap=0,usWinAscent=1030,usWinDescent=260,usWeightClass=400,usWidthClass=5,fsSelection=0xC0,sxHeight=609,sCapHeight=789)
fb.setupPost(isFixedPitch=1);fb.setupMaxp()
ttf=OUT/'ParedezMono-Regular.ttf';fb.save(ttf);ft=TTFont(ttf);removeOverlaps(ft,removeHinting=True,ignoreErrors=False);ft.save(ttf);ft.flavor='woff2';ft.save(OUT/'ParedezMono-Regular.woff2')
assert len(set(v[0] for v in ft['hmtx'].metrics.values()))==1
assert all(i in ft.getBestCmap() for i in range(32,127))
im=Image.new('RGB',(1240,760),'#0d0d0d');dr=ImageDraw.Draw(im);L=ImageFont.truetype(str(ttf),40);S=ImageFont.truetype(str(ttf),18);M=ImageFont.truetype(str(ttf),32)
dr.text((58,42),'paredez mono / regular',font=L,fill='#ededed');dr.text((60,111),'Original fixed-width face / specimen 0.010',font=S,fill='#929292')
rows=['ABCDEFGHIJKLMNOPQRSTUVWXYZ','abcdefghijklmnopqrstuvwxyz','0123456789  I l 1  O 0  Q','!@#$%^&*()_+-=[]{}|'+chr(92)+':;', '<>,.?/'+chr(96)+'~  → ← ↑ ↓ × ±','Ad Paredez.  I build software.','relay 1.0.1 — local Git handoffs','Crème brûlée, español, naïve, Ångström']
for i,row in enumerate(rows):dr.text((58,170+i*65),row,font=M,fill='#e5e5e5' if i<5 else '#a7a7a7')
im.save(OUT/'specimen.png')
p=Image.new('RGB',(960,560),'#0d0d0d');dr=ImageDraw.Draw(p);dr.text((248,207),'Ad Paredez.',font=S,fill='#e5e5e5');dr.text((248,264),'I build software.',font=S,fill='#929292');dr.text((248,321),'relay',font=S,fill='#e5e5e5');dr.text((355,321),'Local Git handoffs for AI coding assistants.',font=S,fill='#929292');dr.text((248,378),'GitHub',font=S,fill='#e5e5e5');p.save(OUT/'site-preview.png')
print('encoded',len(cmap),'fixed advance',575,'sizes',ttf.stat().st_size,(OUT/'ParedezMono-Regular.woff2').stat().st_size)
