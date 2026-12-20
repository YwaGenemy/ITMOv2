#include <iostream>
#include <vector>
using namespace std;

vector<vector<int>> g;
vector<bool> used;

void dfs(int v){
    used[v] = true;
    cout << v << ' ';

    for(int to : g[v]){
        if(!used[to]) dfs(to);
    }
}

int main(){
    int n, m;
    cin >> n >> m;
    g.resize(n + 1);
    used.resize(n + 1);

    for(int i = 0; i < m; i++){
        int u, v;
        cin >> u >> v;
        g[u].push_back(v);
        g[v].push_back(u);
    }

    dfs(1);
    cout << '\n';
}
