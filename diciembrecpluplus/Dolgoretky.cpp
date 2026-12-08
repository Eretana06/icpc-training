#include <iostream>
#include <string>
using namespace std;

int main(){
    int t = 0;
    cin >> t;
    while(t--){
        long long x = 0;
        cin >> x;

        if (x % 2 == 0 && x % 4 != 0){
            cout << "No" << endl;
        } else {
            cout << "Yes" << endl;
        }
    }
    return 0;
}
