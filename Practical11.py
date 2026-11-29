

#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

const int INF = 1000000000;

// Floyd-Warshall Algorithm
void floydWarshall(vector<vector<int>>& dist, int n) {

    for (int k = 0; k < n; k++) {
        for (int i = 0; i < n; i++) {
            for (int j = 0; j < n; j++) {

                if (dist[i][k] != INF && dist[k][j] != INF) {
                    dist[i][j] = min(dist[i][j],
                                     dist[i][k] + dist[k][j]);
                }
            }
        }
    }
}

// Print shortest distance matrix
void printMatrix(const vector<vector<int>>& dist, int n) {

    cout << "\nShortest Distance Matrix:\n";

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {

            if (dist[i][j] == INF) {
                cout << "INF\t";
            } else {
                cout << dist[i][j] << "\t";
            }
        }
        cout << endl;
    }
}

int main() {

    int n;

    cout << "Enter number of vertices: ";
    cin >> n;

    if (n <= 0) {
        cout << "Invalid number of vertices!";
        return 1;
    }

    vector<vector<int>> dist(n, vector<int>(n));

    cout << "Enter adjacency matrix (-1 for no edge):\n";

    for (int i = 0; i < n; i++) {
        for (int j = 0; j < n; j++) {
            cin >> dist[i][j];

            if (dist[i][j] == -1) {
                dist[i][j] = INF;
            }
        }
    }

    floydWarshall(dist, n);

    printMatrix(dist, n);

    return 0;
}
