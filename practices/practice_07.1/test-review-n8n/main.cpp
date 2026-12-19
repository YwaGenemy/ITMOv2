#include <bits/stdc++.h>
#define ing long long 
using namespace std;

int main(){
    int n,m;
    cin >> n >> m;
    vector<int>a(n,0);
    for(int i=0;i<=n;i++)cin >> a[i];

    for(auto el: a){
        cout << el;
    }
}