#include <bits/stdc++.h>
#define ing long long 
using namespace std;

signed main(){
    size_t n; cin >> n;

    vector<int>a(n);
    for(size_t i=0;i<n;i++)cin >> a[i];

    for(auto el: a){
        cout << el;
    }
}