#include <iostream>
#include <algorithm>
using namespace std;

int main(){
    int t;
    cin >> t;

    while(t--){
        int x;
        cin >> x;
        int mejor = x;
        int cargas = 0;

        while (cargas < mejor){
            int vida = x;
            int poder = 1 + cargas;
            int movimientos = cargas;

            while (vida > 0 && movimientos < mejor){
                vida -= poder;
                movimientos++;

                if (poder > 1){
                    poder--;
                }
            }
            if (vida <= 0){
                mejor = min(mejor, movimientos);
            }
            cargas++;
        }
        cout << mejor << endl;
    }
    return 0;
}
