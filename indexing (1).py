Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
a"vijayawada"
SyntaxError: invalid syntax
a="vijayawada"
a[0]
'v'
a[5]
'a'
>>> a[3]+a[4]+a[5]
'aya'
>>> b="i am in calss"
>>> a[0]
'v'
>>> b[0]
'i'
>>> b[2]+
SyntaxError: invalid syntax
>>> c="vijayawada is a royal city"
>>> c[16]+c[17]+c[18]+c[19]+c[20]
'royal'
>>> c[22]+c[23]+c[24]+
SyntaxError: invalid syntax
>>> c[22]+c[23]+c[24]+c[25]
'city'
>>> c[0]+c[1]+
SyntaxError: invalid syntax
>>> c[0]+c[1]+c[2]+c[3]+c[4]+c[5]+c[6]+c[7]+c[8]+c[9]
'vijayawada'
>>> d="vizag is a city of destiny"
>>> d[0]+d[1]+d[2]+d[3]+d[4]
'vizag'
>>> d[11]+d[12]+d[13]+d[14]
'city'
>>> d[19]+d[20]+d[21]+d[22]+d[23]+
SyntaxError: invalid syntax
>>> d[19]+d[20]+d[21]+d[22]+d[23]+d[24]+d[25]
'destiny'
>>> #negative index
>>> a="codegnan of solutions"
>>> a[-1]+a[-2]+a[-3]+a[-4]+a[-5]+a[-6]+a[-7]+a[-8]+a[-9]
'snoitulos'
>>> a[-9]+a[-8]+a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'solutions'
>>> a[-12]+a[-11]
'of'
>>> a[-20]+a[-19]+a[-18]+a[-17]+a[-16]a[-15]+a[-14]+a[-13]
SyntaxError: invalid syntax
>>> a[-20]+a[-19]+a[-18]+a[-17]+a[-16]+a[-15]+a[-14]+a[-13]
'odegnan '
>>> b="i love pyhton"
>>> b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'pyhton'
>>> b[-11]+b[-10]+b[-9]+b[-8]
'love'
