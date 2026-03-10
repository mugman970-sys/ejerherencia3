from clases.herencia1.taxi import Taxi 
from clases.herencia1.auto_particular import AutoParticular
def main(): 
    #coche = Taxi("123-GTO","Versa",1000,"123-a") 
    #print(coche)
    #print("**********************") 
    #coche.encender() 
    #coche.subirPasajeros() 
    #coche.acelerar() 
    #coche.frenar() 
    #coche.cobrarCuota() 
    ap = AutoParticular("123 ","Alfredo ",19," Ford"," Negro"," 987-G")
    print(ap)
    ap.subirAuto()
    ap.arrancarAuto()
    ap.llegarDestino()
    ap.bajandoAuto()
if __name__ == '__main__': 
    main()