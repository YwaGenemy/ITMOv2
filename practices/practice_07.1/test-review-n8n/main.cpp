#include <bits/stdc++.h>
using namespace std;

vector<vector<pair<int,int>>> g;
vector<int> tin, low, bridges;
int timer = 0;

void dfs(int v, int parent = -1){
    tin[v] = low[v] = ++timer;

    for(auto [to, id]: g[v]){
        if(to == parent) continue;

        if(tin[to]){
            low[v] = min(low[v], tin[to]);
        } else {
            dfs(to, v);
            low[v] = min(low[v], low[to]);
            if(low[to] > tin[v]) bridges.push_back(id);
        }
    }
}

int main(){
    int n,m;
    cin >> n >> m;

    g.resize(n+1);
    tin.resize(n+1);
    low.resize(n+1);

    for(int i=1;i<=m;i++){
        int u,v;
        cin >> u >> v;
        g[u].push_back({v,i});
        g[v].push_back({u,i});
    }

    dfs(1);
    sort(bridges.begin(), bridges.end());

    cout << bridges.size() << '\n';
    for(int id: bridges) cout << id << ' ';
    cout << '\n';
}
