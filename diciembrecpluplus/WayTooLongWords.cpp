#include <iostream>
#include <string>
using namespace std;

int main() {
    int n;
    cin >> n;

    while (n--) {
        string palabra;
        cin >> palabra;

        if (palabra.size() > 10) {
            cout << palabra.front() << palabra.size() - 2
                 << palabra.back() << '\n';
        } else {
            cout << palabra << '\n';
        }
    }

    return 0;
}
