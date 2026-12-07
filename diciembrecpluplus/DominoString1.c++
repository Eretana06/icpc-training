#include <iostream>
#include <cmath>
#include <vector>
#include <string.h>

using namespace std;

int main(){
    int t = 0;
    cin >> t;

    while (t--){
        int contadorGrefg = 0;
        int n = 0;
        cin >> n;
        string letras = "";
        cin >> letras;

        for (int i = 0; i < n; i++){
            if (letras[i] == letras[0]){
                contadorGrefg++;
                continue;
            } else {
                break;
            }
        }

        cout << contadorGrefg << endl;
    }
    return 0;
}
