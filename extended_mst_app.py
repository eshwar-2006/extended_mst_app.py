#include <stdio.h>
#include <stdlib.h>

// ---------- Structure Definitions ----------

struct Edge {
    int u, v;        // edge endpoints
    int w;           // original edge weight
    int eff_w;       // effective weight = edge + node[u] + node[v]
};

// For Disjoint Set Union (Union-Find)
struct DSU {
    int parent;
    int rank;
};

// ---------- Function Prototypes ----------
int find_set(struct DSU ds[], int v);
void union_set(struct DSU ds[], int a, int b);
int cmp_edges(const void *a, const void *b);

// ---------- Main Function ----------
int main() {
    int n, m;
    printf("\nEnter number of nodes: ");
    scanf("%d", &n);
    printf("Enter number of edges: ");
    scanf("%d", &m);

    int node_w[n + 1];   // Node weights (1-indexed)
    printf("\nEnter weights for %d nodes:\n", n);
    for (int i = 1; i <= n; i++) {
        printf("Weight of node %d: ", i);
        scanf("%d", &node_w[i]);
    }

    struct Edge edges[m];
    printf("\nEnter %d edges (u v w):\n", m);
    for (int i = 0; i < m; i++) {
        scanf("%d %d %d", &edges[i].u, &edges[i].v, &edges[i].w);
        // Compute effective weight = edge + node weights
        edges[i].eff_w = edges[i].w + node_w[edges[i].u] + node_w[edges[i].v];
    }

    // ---------- Sort edges by effective weight ----------
    qsort(edges, m, sizeof(struct Edge), cmp_edges);

    // ---------- Initialize Disjoint Set ----------
    struct DSU ds[n + 1];
    for (int i = 1; i <= n; i++) {
        ds[i].parent = i;
        ds[i].rank = 0;
    }

    // ---------- Kruskal’s Extended MST ----------
    int edges_used = 0;
    int total_edge_cost = 0;

    printf("\nSelected MST Edges:\n");
    printf("--------------------\n");

    for (int i = 0; i < m && edges_used < n - 1; i++) {
        int u = edges[i].u;
        int v = edges[i].v;
        int w = edges[i].w;
        int ru = find_set(ds, u);
        int rv = find_set(ds, v);

        if (ru != rv) {
            union_set(ds, ru, rv);
            printf("Edge (%d, %d) with edge weight = %d\n", u, v, w);
            total_edge_cost += w;
            edges_used++;
        }
    }

    // ---------- Calculate Total Cost ----------
    int total_node_cost = 0;
    for (int i = 1; i <= n; i++)
        total_node_cost += node_w[i];

    int total_cost = total_node_cost + total_edge_cost;

    printf("\nTotal Node Cost = %d", total_node_cost);
    printf("\nTotal Edge Cost = %d", total_edge_cost);
    printf("\n-----------------------------");
    printf("\n✅ Final Minimum Total Cost = %d\n", total_cost);

    return 0;
}

// ---------- Function Definitions ----------

// Find Set (with Path Compression)
int find_set(struct DSU ds[], int v) {
    if (ds[v].parent != v)
        ds[v].parent = find_set(ds, ds[v].parent);
    return ds[v].parent;
}

// Union by Rank
void union_set(struct DSU ds[], int a, int b) {
    if (ds[a].rank < ds[b].rank)
        ds[a].parent = b;
    else if (ds[a].rank > ds[b].rank)
        ds[b].parent = a;
    else {
        ds[b].parent = a;
        ds[a].rank++;
    }
}

// Compare function for qsort (sort by effective weight)
int cmp_edges(const void *a, const void *b) {
    struct Edge *e1 = (struct Edge *)a;
    struct Edge *e2 = (struct Edge *)b;
    return e1->eff_w - e2->eff_w;
}
