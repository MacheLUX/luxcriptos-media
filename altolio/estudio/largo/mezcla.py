# python3 ../largo/mezcla.py : corre mus.py. Con VERT=1 saltea lo que corresponde a tomas que no están en el corto.
import ast,os
src=open('mus.py').read();g={'__name__':'__main__'}
if not os.environ.get('VERT'):exec(compile(src,'mus.py','exec'),g)
else:
    n=0
    for x in ast.parse(src).body:
        try:exec(compile(ast.Module([x],[]),'mus.py','exec'),g)
        except Exception as e:n+=1
    print('salteadas',n)
