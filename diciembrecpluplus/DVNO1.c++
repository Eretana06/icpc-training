#include <iostream>
#include <vector>

using namespace std;
int main(){

    int t = 0;
    cin >> t;

    while (t--){
        int n, k;
        cin >> n >> k;


        //frecuencias[x] indica cúantas veces aparece x.
        vector<int> frecuencias(n + 1, 0);

        for (int i = 0; i < n; i++){
            int numero;
            cin >> numero;
            frecuencias[numero]++;
        }

        int disponibles = 0;
        int respuesta = 0;


        //Buscamos formar grupos con máximo 0, luego 1, luego 2...
        for (int valor = 0; valor <= n; valor++){
            //Agrupamos las aparaciones del valor actual.
            disponibles += frecuencias[valor];


            //Necesitamos que exista este valor y tener k elementos.
            if (frecuencias[valor] == 0 || disponibles < k){
                break;
            }


            //Usamos k elementos para formar un grupo con este maximo.
            disponibles -= k;

            //Conseguimos los máximos de 0 hasta valor.
            // El siguiente número que falta es valor + 1.
            respuesta = valor + 1;
    }
        cout << respuesta << endl;
}
    return 0;
}
