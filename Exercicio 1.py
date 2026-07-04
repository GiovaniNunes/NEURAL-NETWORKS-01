import numpy as np
y=np.array([[0.01],[0.99]])
x=np.array([[0.05],[0.1]])
b1=np.array([[0.35],[0.35]])
w1=np.array([[0.15,0.2],[0.25,0.3]])
h=w1@x+b1
def f(u):
    act=1/(1+np.exp(-u))
    return (act)
gh=f(h)
b2=np.array([[0.6],[0.6]])
w2=np.array([[0.4,0.45],[0.5,0.55]])
o=w2@gh+b2
go=f(o)

erro=((y-go)**2)/2
dE_dgo=np.hstack((-(y-go),-(y-go)))
dgo_do=np.hstack((go*(1-go),go*(1-go)))
du_dw= np.hstack((gh, gh))
de_dw=dE_dgo*dgo_do*du_dw
eta=0.5
new_w2=w2-eta*de_dw
    
print("gh",gh)
print("go",go)
print("erro",erro)
print("dE_dgo",dE_dgo)
print("dgo_do",dgo_do)
print("du_dw",du_dw)
print("de_dw",de_dw)
print("eta*de_dw",eta*de_dw)
print("w1",w1)
print("new_w2",new_w2)