#include <iostream>
#include <vector>
#include <set>
using namespace std;

void solve(){
    int n;
    string s;
    cin >> n >> s;
    set <string> posibles;

    for (int i = 0; i < n; ++i){
        if (s[i] == s[i + 1]){
            string original = s.substr(0,i) + s.substr(i + 1);
            posibles.insert(original);
        }
    }
    cout << posibles.size() << endl;
}


int main(){
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int t = 0;
    cin >> t;

    while (t--){
        solve();
    }
}
