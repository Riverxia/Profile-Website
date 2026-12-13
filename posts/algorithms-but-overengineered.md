---
title: Algorithms, but Overengineered
date: 2026-12-05
description: An unnecessarily disrespectful examination of humanity's attempts to perform fewer operations.
tags: algorithms, competitive programming, humor
series: computing-but-disrespectful
---

*An unnecessarily disrespectful examination of humanity's attempts to perform fewer operations.*

An algorithm is a finite procedure for solving a computational problem.

A good algorithm solves the problem correctly.

An efficient algorithm solves the problem without consuming an unreasonable quantity of resources.

A competitive programming algorithm solves the problem within two seconds on a machine whose specifications have been communicated through an approximately worded sentence.

These are related objectives.

They are not identical.

## I. Asymptotic Complexity: Financial Planning for Operations

| Complexity | Description |
|---|---|
| $O(1)$ | The input size is not invited into the discussion. |
| $O(\log\log n)$ | We have logarithmically reduced an already logarithmic inconvenience. |
| $O(\log n)$ | Repeatedly eliminate a substantial portion of your problems. |
| $O(\sqrt{n})$ | We have negotiated a compromise with the input size. |
| $O(n)$ | Everyone receives exactly one administrative visit. |
| $O(n\log n)$ | Everyone receives a logarithmic quantity of administrative attention. |
| $O(n\log^2 n)$ | There was a data structure inside the data structure. |
| $O(n\sqrt{n})$ | The constraints have been carefully selected to permit this. |
| $O(n^2)$ | Everyone would like to meet everyone else. |
| $O(n^3)$ | Three nested loops have acquired mathematical legitimacy. |
| $O(2^n)$ | Every subset has been granted representation. |
| $O(3^n)$ | Every subset has brought its own subsets. |
| $O(n!)$ | Every possible organizational hierarchy must be investigated. |
| $O(n^n)$ | The constraints are presumably decorative. |
| $O(\alpha(n))$ | Technically not constant. Administratively constant. |
| Pseudopolynomial | Polynomial in a number rather than the number of bits required to represent it. Surprise. |

### Asymptotic notation

| Notation | Description |
|---|---|
| O | An asymptotic upper bound. |
| Ω | An asymptotic lower bound. |
| Θ | We have established both contractual limits. |
| o | Eventually, my growth becomes negligible compared with yours. |
| ω | Eventually, your growth becomes negligible compared with mine. |
| Amortized complexity | Individual operations may behave irresponsibly. The sequence has a budget. |
| Expected complexity | Probability has accepted partial responsibility. |
| Worst-case complexity | Assume the input has developed personal objections to your implementation. |

Big-O notation deliberately ignores constant factors.

The online judge does not.

## II. Sorting: Establishing an Administrative Hierarchy

| Algorithm | Description |
|---|---|
| Bubble sort | Adjacent elements repeatedly express dissatisfaction with their arrangement. |
| Selection sort | Find the smallest thing. Promote it. Repeat. |
| Insertion sort | Every new arrival must find its appropriate social position. |
| Merge sort | Divide society into manageable groups, organize them, and reunite them. |
| Quicksort | Select a representative. Divide everyone according to their relationship with it. |
| Heapsort | Management repeatedly removes the most important employee. |
| Counting sort | Comparisons have been replaced by an attendance register. |
| Radix sort | Numbers have been organized one digit at a time. |
| Bucket sort | Distribute the problem into smaller problems and hope the distribution is reasonable. |
| Shellsort | Insertion sort has developed long-distance relationships. |
| Timsort | The input may already possess organizational structure. Exploit it. |
| Introsort | Quicksort has been given a contingency plan. |
| Bogo sort | Probability has been assigned responsibilities it did not request. |
| Sorting network | Every comparison has been scheduled before the input arrives. |

### Merge sort

```cpp
void msort(vector<int>& a, int l, int r) {
    if (r-l <= 1) return;
    int m = (l+r)/2;
    msort(a,l,m);
    msort(a,m,r);
    inplace_merge(a.begin()+l,
                  a.begin()+m,
                  a.begin()+r);
}
```

The recursive decomposition is elegant.

The standard library has been assigned the inconvenient part.

### Counting sort

```cpp
void csort(vector<int>& a, int K) {
    vector<int> cnt(K+1);
    for (int x : a) ++cnt[x];
    int p = 0;
    for (int x=0; x<=K; ++x)
        while (cnt[x]--) a[p++] = x;
}
```

Assumes every value belongs to `[0,K]`.

Complexity: O(n+K).

The comparison-sorting lower bound has not been violated.

We have simply declined to participate in the comparison model.

## III. Binary Search: Systematic Doubt

Binary search repeatedly eliminates portions of a search space using a monotone predicate.

It is conceptually straightforward.

It has nevertheless generated several competing templates, countless off-by-one errors, and an entire category of competitive programming problems in which the difficult part is establishing what should be searched.

| Technique | Description |
|---|---|
| Binary search | Repeatedly express doubt about half the possibilities. |
| Lower bound | Find the first acceptable applicant. |
| Upper bound | Find the first applicant who strictly exceeds expectations. |
| Binary search on answer | We cannot construct the optimum directly, but we can interrogate proposed optima. |
| Ternary search | The objective function has agreed to be unimodal. |
| Exponential search | We do not know where the search space ends. Expand our jurisdiction. |
| Parallel binary search | Several searches have agreed to share administrative expenses. |
| Fractional cascading | Subsequent searches have been given directions from the previous search. |

### First true

```cpp
template<class F>
ll first_true(ll l, ll r, F ok) {
    while (l < r) {
        ll m = l + (r-l)/2;
        if (ok(m)) r = m;
        else l = m+1;
    }
    return l;
}
```

Assumes a false-to-true monotone predicate, a true upper endpoint, and representable interval arithmetic.

The implementation is approximately six lines.

Proving the predicate is monotone may require two pages.

### Binary search on answer

The problem asks for the minimum possible maximum.

This is a suspicious phrase.

The competitive programmer has already started writing `check(mid)`.

## IV. Two Pointers and Sliding Windows: Coordinated Movement

| Technique | Description |
|---|---|
| Two pointers | Two indices have agreed not to reconsider their previous locations. |
| Sliding window | The relevant portion of the array has become geographically mobile. |
| Monotonic queue | Candidates that can no longer win have been dismissed. |
| Monotonic stack | Previous elements have been retained according to their future usefulness. |
| Sweep line | Geometry has been converted into chronological administration. |
| Rotating calipers | Two pointers have acquired a convex polygon. |

### Longest subarray with sum at most K

```cpp
int longest(vector<int>& a, ll K) {
    int ans=0, l=0;
    ll sum=0;
    for (int r=0; r<(int)a.size(); ++r) {
        sum += a[r];
        while (l<=r && sum>K)
            sum -= a[l++];
        ans=max(ans,r-l+1);
    }
    return ans;
}
```

Requires nonnegative array elements and K ≥ 0.

The monotonicity is the algorithm.

The pointers are merely its employees.

### Next strictly greater element

```cpp
vector<int> nxt(vector<int>& a) {
    int n=a.size();
    vector<int> ans(n,-1), st;
    for (int i=0; i<n; ++i) {
        while (!st.empty() && a[st.back()]<a[i]) {
            ans[st.back()]=i;
            st.pop_back();
        }
        st.push_back(i);
    }
    return ans;
}
```

Every index enters the stack once.

Every index leaves at most once.

The nested loop has been acquitted of quadratic complexity.

## V. Prefix Sums: Remembering Arithmetic

| Technique | Description |
|---|---|
| Prefix sum | We have calculated the historical total in advance. |
| Suffix sum | The same historical total, but facing the other direction. |
| Difference array | Record where the changes begin and end. Reconstruct the consequences later. |
| Prefix XOR | Arithmetic has been replaced by parity disagreements. |
| 2D prefix sum | Rectangular accounting through inclusion-exclusion. |
| Imos method | Range updates have been converted into boundary events. |
| SOS DP | Every bitmask would like information about its submasks. |

### Prefix sums

```cpp
vector<ll> p(n+1);
for (int i=0; i<n; ++i)
    p[i+1]=p[i]+a[i];

auto sum = [&](int l,int r) {
    return p[r]-p[l];
};
```

The interval is half-open.

This is a deliberate architectural decision intended to reduce future suffering.

### Range additions

```cpp
vector<ll> d(n+1);

auto add = [&](int l,int r,ll x) {
    d[l]+=x;
    d[r]-=x;
};

for (int i=1; i<n; ++i)
    d[i]+=d[i-1];
```

Range updates on `[l,r)` are constant time before reconstruction.

The array has deferred its administrative obligations.

### SOS DP

```cpp
for (int b=0; b<k; ++b)
    for (int m=0; m<(1<<k); ++m)
        if (m&(1<<b))
            f[m]+=f[m^(1<<b)];
```

Afterward, `f[m]` contains the sum of the original values over all submasks of `m`.

Complexity: O(k·2ᵏ).

The naive submask enumeration has been informed that its O(3ᵏ) budget is unacceptable.

## VI. Greedy Algorithms: Confidence with a Proof

A greedy algorithm makes locally optimal decisions.

Sometimes these decisions produce a globally optimal solution.

Sometimes they produce a very convincing wrong answer.

The distinction is generally established through mathematics rather than enthusiasm.

| Technique | Description |
|---|---|
| Exchange argument | Replace part of an optimal solution with my decision. Observe that nothing became worse. |
| Staying ahead | My solution remains at least as respectable as yours throughout the process. |
| Cut property | The cheapest appropriate connection across this boundary is safe to select. |
| Matroid greedy | Your independence system has satisfied sufficiently sophisticated admission requirements. |
| Huffman coding | Frequently occurring symbols have been granted shorter administrative identities. |
| Interval scheduling | Finish early. Leave room for other appointments. |
| Kruskal | Cheapest acceptable edge first. |
| Prim | Expand the existing territory using the cheapest available connection. |

### Interval scheduling

```cpp
sort(seg.begin(),seg.end(),[](auto a,auto b) {
    return a.second<b.second;
});

ll last=LLONG_MIN;
int ans=0;
for (auto [l,r] : seg)
    if (l>=last)
        ++ans,last=r;
```

Select the maximum number of compatible half-open intervals.

The earliest finishing interval has the least objectionable effect on the future.

### The greedy development cycle

Observe a pattern.

Implement the pattern.

Pass the samples.

Develop a proof.

Discover that the proof is actually a counterexample.

Begin dynamic programming.

## VII. Graph Traversal: Social Network Investigation

| Algorithm | Description |
|---|---|
| DFS | Pursue one relationship until further investigation becomes impossible. |
| BFS | Investigate everyone at the current social distance before expanding outward. |
| Multi-source BFS | Several investigations have been launched simultaneously. |
| Bidirectional BFS | Both endpoints have agreed to meet somewhere in the middle. |
| Flood fill | Determine the full extent of this geographically connected problem. |
| Topological sort | Establish an ordering that satisfies everyone's prerequisites. |
| Euler tour | The tree has been assigned a chronological representation. |

### BFS

```cpp
vector<int> d(n,-1);
queue<int> q;
d[s]=0;
q.push(s);

while (!q.empty()) {
    int u=q.front(); q.pop();
    for (int v:g[u])
        if (d[v]==-1)
            d[v]=d[u]+1,q.push(v);
}
```

Shortest paths in an unweighted graph.

The queue has become a distance-based administrative institution.

### Kahn's algorithm

```cpp
queue<int> q;
vector<int> order;

for (int i=0; i<n; ++i)
    if (!indeg[i]) q.push(i);

while (!q.empty()) {
    int u=q.front(); q.pop();
    order.push_back(u);
    for (int v:g[u])
        if (--indeg[v]==0) q.push(v);
}
```

If fewer than n vertices are processed, the graph contains a cycle.

Bazel would like to know who declared these dependencies.

## VIII. Shortest Paths: Transportation Economics

| Algorithm | Description |
|---|---|
| BFS | Every journey costs the same. |
| 0-1 BFS | Certain journeys are free. The queue has acquired two entrances. |
| Dijkstra | Greedy, but legally justified. |
| Bellman–Ford | Dijkstra has encountered negative emotions. |
| SPFA | Bellman–Ford has acquired a queue and unreliable performance expectations. |
| Floyd–Warshall | Three nested loops. Surprisingly legitimate. |
| Johnson | Negative edge weights have undergone financial restructuring. |
| A* | Dijkstra has been given an informed opinion about the destination. |
| DAG shortest path | The graph has already agreed on the order in which its problems should be solved. |
| Dial's algorithm | The priority queue has been replaced by appropriately indexed buckets. |

### Dijkstra

```cpp
vector<ll> d(n,LLONG_MAX);
priority_queue<pair<ll,int>,
    vector<pair<ll,int>>,
    greater<pair<ll,int>>> pq;

d[s]=0;
pq.emplace(0,s);

while (!pq.empty()) {
    auto [du,u]=pq.top(); pq.pop();
    if (du!=d[u]) continue;
    for (auto [v,w]:g[u])
        if (du+w<d[v])
            pq.emplace(d[v]=du+w,v);
}
```

Requires nonnegative edge weights and representable distance arithmetic.

The priority queue contains outdated information.

We have decided that removing it proactively is unnecessary.

### 0-1 BFS

```cpp
vector<int> d(n,INT_MAX);
deque<int> q;
d[s]=0;
q.push_front(s);

while (!q.empty()) {
    int u=q.front(); q.pop_front();
    for (auto [v,w]:g[u]) {
        if (d[u]+w>=d[v]) continue;
        d[v]=d[u]+w;
        if (w) q.push_back(v);
        else q.push_front(v);
    }
}
```

Requires weights in `{0,1}`.

The heap has been dismissed because the edge weights agreed to cooperate.

### Floyd–Warshall

```cpp
for (int k=0; k<n; ++k)
    for (int i=0; i<n; ++i)
        for (int j=0; j<n; ++j)
            if (d[i][k]!=INF && d[k][j]!=INF)
                d[i][j]=min(d[i][j],
                            d[i][k]+d[k][j]);
```

Initialize diagonal entries to zero and absent edges to INF. Finite sums must remain representable.

The intermediate vertex loop must be outermost.

The programmer has changed the loop order because it looked more natural.

The recurrence has objections.

## IX. Connectivity: Graphs with Relationship Problems

| Algorithm | Description |
|---|---|
| DSU | These individuals belong to the same administrative organization. |
| Path compression | Everyone should report directly to senior management where possible. |
| Union by size | Smaller organizations are absorbed into larger ones. |
| Kosaraju | Investigate the graph. Reverse everyone's relationships. Investigate again. |
| Tarjan SCC | DFS has acquired a stack and sophisticated knowledge of social relationships. |
| Bridge finding | Identify connections whose removal would cause a diplomatic incident. |
| Articulation points | Identify individuals holding the organization together. |
| Biconnected components | Connectivity has acquired redundancy requirements. |
| 2-SAT | Your Boolean implications have become a graph with existential concerns. |

### Disjoint set union

```cpp
struct DSU {
    vector<int> p,sz;
    DSU(int n):p(n),sz(n,1) {
        iota(p.begin(),p.end(),0);
    }
    int find(int x) {
        return p[x]==x ? x : p[x]=find(p[x]);
    }
    bool unite(int a,int b) {
        a=find(a); b=find(b);
        if (a==b) return false;
        if (sz[a]<sz[b]) swap(a,b);
        p[b]=a; sz[a]+=sz[b];
        return true;
    }
};
```

Amortized O(α(n)) per operation.

The inverse Ackermann function has entered competitive programming primarily to explain why something that behaves like constant time is not technically constant time.

### Tarjan SCC

```cpp
void dfs(int u) {
    tin[u]=low[u]=++timer;
    st.push_back(u);
    on[u]=true;

    for (int v:g[u]) {
        if (!tin[v]) {
            dfs(v);
            low[u]=min(low[u],low[v]);
        } else if (on[v])
            low[u]=min(low[u],tin[v]);
    }

    if (low[u]==tin[u]) {
        int v;
        do {
            v=st.back(); st.pop_back();
            on[v]=false;
            comp[v]=cc;
        } while (v!=u);
        ++cc;
    }
}
```

Assumes zero-initialized traversal state, an initially empty stack, and a DFS invocation for every unvisited vertex.

The entire strongly connected component has been identified through a carefully maintained understanding of which vertices remain administratively unresolved.

## X. Minimum Spanning Trees: Infrastructure Procurement

| Algorithm | Description |
|---|---|
| Kruskal | Sort the proposed infrastructure projects by cost. Reject unnecessary connections. |
| Prim | Expand the existing infrastructure one affordable connection at a time. |
| Borůvka | Every component independently identifies its cheapest diplomatic relationship. |
| Manhattan MST | Geometry has been subjected to enough transformations that most candidate edges become unnecessary. |
| Euclidean MST | The complete graph is enormous. Computational geometry would like to intervene. |

### Kruskal

```cpp
sort(edges.begin(),edges.end());
DSU uf(n);
ll cost=0;

for (auto [w,u,v]:edges)
    if (uf.unite(u,v))
        cost+=w;
```

Assumes edges are tuples ordered by weight.

For a disconnected graph, this produces a minimum spanning forest.

The graph has acquired infrastructure without purchasing any redundant roads.

## XI. Network Flow: Water Has Become Mathematics

| Algorithm | Description |
|---|---|
| Ford–Fulkerson | Find an augmenting path. Increase flow. Repeat until circumstances permit retirement. |
| Edmonds–Karp | Augmenting paths must satisfy a shortest-path preference. |
| Dinic | The flow network has acquired organizational levels. |
| Push–relabel | Water pressure has become an algorithm. |
| Min-cost max-flow | Water pressure has acquired an accounting department. |
| Capacity scaling | Deal with substantial opportunities before minor inconveniences. |
| Residual graph | Previous decisions remain partially reversible. |
| Min-cut | Identify the cheapest boundary separating two administrative populations. |
| Circulation with demands | Every vertex has contractual flow obligations. |

### Dinic's algorithm

```cpp
struct Dinic {
    struct E { int v,rev; ll cap; };
    vector<vector<E>> g;
    vector<int> lv,it;

    Dinic(int n):g(n),lv(n),it(n) {}

    void add(int u,int v,ll c) {
        int a=g[u].size(), b=g[v].size();
        g[u].push_back({v,b+(u==v),c});
        g[v].push_back({u,a,0});
    }

    bool bfs(int s,int t) {
        fill(lv.begin(),lv.end(),-1);
        queue<int> q;
        lv[s]=0; q.push(s);
        while (!q.empty()) {
            int u=q.front(); q.pop();
            for (auto& e:g[u])
                if (e.cap>0 && lv[e.v]<0)
                    lv[e.v]=lv[u]+1,q.push(e.v);
        }
        return lv[t]>=0;
    }

    ll dfs(int u,int t,ll f) {
        if (u==t) return f;
        for (int& i=it[u]; i<(int)g[u].size(); ++i) {
            auto& e=g[u][i];
            if (e.cap<=0 || lv[e.v]!=lv[u]+1)
                continue;
            ll x=dfs(e.v,t,min(f,e.cap));
            if (x) {
                e.cap-=x;
                g[e.v][e.rev].cap+=x;
                return x;
            }
        }
        return 0;
    }

    ll flow(int s,int t) {
        ll ans=0;
        while (bfs(s,t)) {
            fill(it.begin(),it.end(),0);
            while (ll f=dfs(s,t,LLONG_MAX))
                ans+=f;
        }
        return ans;
    }
};
```

Assumes nonnegative capacities, distinct source and sink, and representable total flow.

General worst-case complexity: O(V²E), with better bounds for important special cases.

The reverse edges are not optional.

They are the algorithm's mechanism for reconsidering previous administrative decisions.

### The max-flow modeling experience

The problem contains employees, schedules, factories, or assignments.

There is no mention of water.

The competitive programmer has introduced water.

## XII. Matching: Computational Human Resources

| Algorithm | Description |
|---|---|
| Kuhn's algorithm | Find someone an available partner, potentially reorganizing previous arrangements. |
| Hopcroft–Karp | Several compatible reorganizations have been scheduled simultaneously. |
| Hungarian algorithm | Management would like an optimal assignment of responsibilities. |
| Edmonds' blossom | Odd cycles have been administratively contracted. |
| Stable marriage | Everyone has preferences. We require the absence of mutually preferable unauthorized arrangements. |
| Hall's theorem | Every subset of applicants must have sufficient collective opportunities. |
| Kőnig's theorem | Bipartite matching and minimum vertex cover have established an unexpected equality. |

### Kuhn matching

```cpp
bool aug(int u) {
    if (vis[u]) return false;
    vis[u]=true;
    for (int v:g[u])
        if (mt[v]==-1 || aug(mt[v])) {
            mt[v]=u;
            return true;
        }
    return false;
}
```

Initialize right-side matches to -1. Clear left-side visitation before attempting each unmatched left vertex.

The matching is not necessarily permanent.

Previous assignments may be reconsidered to accommodate another applicant.

## XIII. Dynamic Programming: Remember Your Problems

Dynamic programming solves problems by combining solutions to related subproblems.

The difficult part is identifying a state representation that retains precisely the information necessary for future decisions.

Too little information produces incorrect answers.

Too much information produces memory limit exceeded.

| Technique | Description |
|---|---|
| Memoization | We have answered this question before. |
| Tabulation | We have scheduled all the questions in advance. |
| Knapsack DP | Your resources have been assigned a budget. |
| Interval DP | Every contiguous neighborhood has its own administrative problem. |
| Digit DP | Numbers have been decomposed into digit-by-digit legal proceedings. |
| Bitmask DP | Subsets have acquired integer identities. |
| Profile DP | The boundary between processed and unprocessed territory contains the relevant paperwork. |
| Tree DP | Every subordinate reports information to management. |
| Rerooting DP | Everyone would like an opportunity to become management. |
| DAG DP | The dependency graph has agreed not to contain circular obligations. |
| Probability DP | Uncertainty has been organized into states. |
| Expectation DP | We are calculating the average consequences of uncertainty. |
| Game DP | Your opponent has been assumed to make inconveniently optimal decisions. |

### 0-1 knapsack

```cpp
vector<ll> dp(W+1);

for (auto [w,v]:items)
    for (int j=W; j>=w; --j)
        dp[j]=max(dp[j],dp[j-w]+v);
```

Complexity: O(nW), pseudopolynomial.

The loop runs backward.

Running it forward gives the item permission to reproduce.

### Longest increasing subsequence

```cpp
vector<int> t;
for (int x:a) {
    auto it=lower_bound(t.begin(),t.end(),x);
    if (it==t.end()) t.push_back(x);
    else *it=x;
}
int ans=t.size();
```

Complexity: O(n log n).

The array `t` stores minimal achievable tail values, not necessarily an actual subsequence.

The implementation is six lines.

The invariant is the entire solution.

### Bitmask TSP

```cpp
dp[1][0]=0;

for (int m=1; m<(1<<n); ++m)
    for (int u=0; u<n; ++u)
        if ((m>>u&1) && dp[m][u]!=INF)
            for (int v=0; v<n; ++v)
                if (!(m>>v&1))
                    dp[m|(1<<v)][v]=min(
                        dp[m|(1<<v)][v],
                        dp[m][u]+w[u][v]);
```

Initialize all other states to INF. This computes paths starting at vertex zero; add the return edge when evaluating a tour.

Complexity: O(n²2ⁿ).

The traveling salesperson has agreed to operate in a geographically small universe.

## XIV. DP Optimization: Your Recurrence Has Hidden Potential

| Optimization | Description |
|---|---|
| Rolling array | Previous states have exceeded their useful lifetimes. |
| Prefix minima | We have maintained the best historical decision. |
| Monotonic queue optimization | Inferior candidates have been dismissed before their formal interviews. |
| Divide-and-conquer DP | Optimal decisions have demonstrated monotonic behavior. |
| Knuth optimization | Your interval recurrence has satisfied specific mathematical admission requirements. |
| Convex hull trick | Your recurrence has unexpectedly become geometry. |
| Li Chao tree | Your geometry has acquired a segment tree. |
| SMAWK | Your matrix is totally monotone. We will decline to inspect most of it. |
| Aliens trick | Your cardinality constraint has been converted into a financial penalty. |
| Bitset optimization | Several Boolean transitions have agreed to share a machine instruction. |

### Divide-and-conquer optimization

For a recurrence of the form

$$
\mathrm{dp}[m] = \min_{0 \le k < m}\bigl(\mathrm{prev}[k] + \mathrm{cost}(k,m)\bigr)
$$

```cpp
void solve(int l,int r,int optl,int optr) {
    if (l>r) return;
    int m=(l+r)/2, best=optl;
    dp[m]=INF;

    for (int k=optl; k<=min(m-1,optr); ++k) {
        if (prev[k]==INF) continue;
        ll x=prev[k]+cost(k,m);
        if (x<dp[m])
            dp[m]=x,best=k;
    }

    solve(l,m-1,optl,best);
    solve(m+1,r,best,optr);
}
```

Requires monotone optimal split points and valid candidate ranges. With constant-time cost evaluation, a standard layer takes O(n log n).

The algorithm is not applicable merely because the recurrence contains two nested loops.

The proof is mandatory.

### Knuth optimization

For suitable interval recurrences:

```cpp
for (int i=0; i<n; ++i)
    dp[i][i]=0,opt[i][i]=i;

for (int len=2; len<=n; ++len)
    for (int l=0,r=len-1; r<n; ++l,++r) {
        dp[l][r]=INF;
        for (int k=opt[l][r-1];
             k<=min(r-1,opt[l+1][r]); ++k) {
            ll x=dp[l][k]+dp[k+1][r]+cost(l,r);
            if (x<=dp[l][r])
                dp[l][r]=x,opt[l][r]=k;
        }
    }
```

Requires the appropriate monotonicity of optimal split points, typically established through conditions such as the quadrangle inequality and interval monotonicity.

The O(n³) interval DP has been reduced to O(n²).

Donald Knuth has once again made the programmer's implementation shorter and their proof longer.

### Bitset subset sum

```cpp
bitset<MAX_SUM+1> dp;
dp[0]=1;

for (int x:a)
    dp |= dp<<x;
```

Assumes nonnegative item weights.

A substantial quantity of Boolean DP has been compressed into one expression.

The hardware has finally been consulted.

## XV. Offline Algorithms: Answering Questions Out of Order

| Algorithm | Description |
|---|---|
| Mo's algorithm | We have reorganized the questions because answering them in order was inefficient. |
| Mo with modifications | The questions have acquired historical versions of the array. |
| Mo on trees | The tree has been flattened so that the questions can be reorganized. |
| Hilbert ordering | The query endpoints have acquired a space-filling curve. |
| CDQ divide and conquer | Time has become another dimension of the problem. |
| Parallel binary search | Several independent investigations have synchronized their rounds of questioning. |
| Offline dynamic connectivity | Connectivity changes have been reorganized into intervals of historical relevance. |
| Sweep line | Events have been sorted chronologically. |
| Coordinate compression | Large numbers have been stripped of everything except their relative ordering. |

### Mo's algorithm

```cpp
int B=max(1,(int)sqrt(n));

sort(qs.begin(),qs.end(),[&](auto a,auto b) {
    int x=a.l/B,y=b.l/B;
    if (x!=y) return x<y;
    return x&1 ? a.r>b.r : a.r<b.r;
});

int l=0,r=-1;
for (auto q:qs) {
    while (l>q.l) add(--l);
    while (r<q.r) add(++r);
    while (l<q.l) rem(l++);
    while (r>q.r) rem(r--);
    ans[q.id]=get();
}
```

For inclusive intervals and suitable constant-time update operations.

Typical complexity with this block size: O(q log q + (n+q)√n).

The original query order has been declared an unnecessary constraint.

### Submask enumeration

```cpp
for (int s=m;;s=(s-1)&m) {
    process(s);
    if (!s) break;
}
```

Enumerating every submask of every k-bit mask takes O(3ᵏ).

The programmer sees two nested loops over masks and assumes O(4ᵏ).

Combinatorics has requested a correction.

## XVI. Tree Algorithms: Graphs That Have Agreed to Behave

Trees are connected acyclic graphs.

This restriction is extraordinarily useful.

A significant portion of advanced competitive programming consists of transforming a problem until it resembles a tree, and then developing sophisticated machinery to compensate for the transformation.

| Algorithm | Description |
|---|---|
| Euler tour flattening | Subtrees have become contiguous intervals. |
| Binary lifting | We have established exponentially distant administrative superiors. |
| LCA | Identify the nearest shared ancestor in the organizational hierarchy. |
| Heavy-light decomposition | Important relationships have been organized into chains. |
| Centroid decomposition | Divide the tree without allowing any remaining component to become excessively large. |
| DSU on tree | Smaller administrative records have been merged into larger ones. |
| Small-to-large merging | Relocate each record only when the destination is sufficiently substantial. |
| Rerooting | Recalculate everyone's perspective on the organization. |
| Virtual tree | Most vertices are irrelevant to this particular meeting. |
| Link-cut tree | The organizational hierarchy may be modified dynamically. |
| Top tree | Dynamic forests have acquired hierarchical cluster abstractions. |
| Prüfer sequence | A labeled tree has been compressed into a sequence of length n−2. |

### Binary lifting

```cpp
for (int j=1; j<LOG; ++j)
    for (int u=0; u<n; ++u)
        up[j][u]=up[j-1][up[j-1][u]];

int jump(int u,int k) {
    for (int j=0; j<LOG; ++j)
        if (k>>j&1) u=up[j][u];
    return u;
}
```

Initialize `up[0]` with parents, make the root its own parent, and choose LOG large enough for all supported jumps.

The tree has acquired a sparse table for ancestry.

### Lowest common ancestor

```cpp
int lca(int u,int v) {
    if (dep[u]<dep[v]) swap(u,v);
    u=jump(u,dep[u]-dep[v]);
    if (u==v) return u;

    for (int j=LOG-1; j>=0; --j)
        if (up[j][u]!=up[j][v])
            u=up[j][u],v=up[j][v];

    return up[0][u];
}
```

The two vertices have been promoted until their immediate administrative superior is identical.

### Centroid decomposition

Find a vertex whose removal leaves no component larger than half the original component.

Remove it.

Recursively process the remaining components.

Each vertex participates in O(log n) decomposition levels.

The tree has been repeatedly subjected to organizational restructuring.

### Heavy-light decomposition

Every non-leaf vertex identifies a largest child subtree.

That edge becomes heavy.

The remaining child edges become light.

Any root-to-vertex path crosses only O(log n) light edges.

The tree has established a preferred career trajectory for certain children.

A conventional segment tree can now answer many path queries in O(log² n).

The segment tree has acquired jurisdiction over an object that was not originally an array.

## XVII. String Algorithms: Text Has Become Mathematics

| Algorithm | Description |
|---|---|
| KMP | A mismatch does not require forgetting everything we learned. |
| Z-function | How much of the original string appears again at this position? |
| Rabin–Karp | String equality has become a probabilistic arithmetic question. |
| Aho–Corasick | Several pattern searches have formed a cooperative institution. |
| Suffix array | Every suffix has been assigned a lexicographic position. |
| LCP array | Neighboring suffixes have documented their common history. |
| Suffix tree | Every suffix has acquired compressed tree accommodation. |
| Suffix automaton | Substrings have been grouped according to their ending-position behavior. |
| Manacher | Palindromes have been subjected to linear-time symmetry investigations. |
| Eertree | Palindromes have acquired a dedicated graph of relationships. |
| Duval | The string has been divided into Lyndon words. |
| Booth | The string would like its lexicographically smallest rotational identity. |
| Ukkonen | Suffix-tree construction has become an online process. |

### Prefix function

```cpp
vector<int> pi(s.size());

for (int i=1; i<(int)s.size(); ++i) {
    int j=pi[i-1];
    while (j && s[i]!=s[j])
        j=pi[j-1];
    if (s[i]==s[j]) ++j;
    pi[i]=j;
}
```

The string has documented the longest proper border of every prefix.

KMP uses this information to avoid reconsidering comparisons that have already been resolved.

### Z-function

```cpp
int n=s.size();
vector<int> z(n);

for (int i=1,l=0,r=0; i<n; ++i) {
    if (i<r) z[i]=min(r-i,z[i-l]);
    while (i+z[i]<n && s[z[i]]==s[i+z[i]])
        ++z[i];
    if (i+z[i]>r) l=i,r=i+z[i];
}
```

The current matching interval has been reused as historical evidence.

### Manacher: odd palindromes

```cpp
vector<int> d(n);

for (int i=0,l=0,r=-1; i<n; ++i) {
    int k=i>r ? 1 : min(d[l+r-i],r-i+1);
    while (i-k>=0 && i+k<n && s[i-k]==s[i+k])
        ++k;
    d[i]=k--;
    if (i+k>r) l=i-k,r=i+k;
}
```

`d[i]` counts the odd palindrome radius including its center.

Even palindromes require a corresponding pass or an appropriate transformed representation.

Symmetry has been converted into reusable computational information.

## XVIII. Number Theory: Arithmetic Has Developed Infrastructure

| Algorithm | Description |
|---|---|
| Euclidean algorithm | Repeatedly replace the larger problem with its remainder. |
| Extended Euclid | The greatest common divisor has supplied documentation of its ancestry. |
| Binary exponentiation | Repeated multiplication has been reorganized according to binary representation. |
| Modular inverse | Division has acquired legal restrictions. |
| Chinese remainder theorem | Several modular jurisdictions have agreed on a common integer. |
| Sieve of Eratosthenes | Composite numbers have been systematically disqualified. |
| Linear sieve | Every composite receives a carefully controlled administrative visit. |
| Segmented sieve | The prime-number investigation has exceeded its contiguous memory allowance. |
| Miller–Rabin | A number must satisfy a series of increasingly suspicious primality interviews. |
| Pollard rho | Integer factorization has acquired a randomized cycle investigation. |
| Baby-step giant-step | The discrete logarithm has been divided into two differently sized walking schedules. |
| Lucas' theorem | Binomial coefficients have been decomposed according to base-p digits. |
| Möbius inversion | Inclusion-exclusion has acquired a number-theoretic identity. |
| Euler's totient | Count the integers with which this integer has a respectable coprimality relationship. |

### Binary exponentiation

```cpp
ll power(ll a,ll b,ll mod) {
    ll r=1%mod;
    while (b) {
        if (b&1) r=(__int128)r*a%mod;
        a=(__int128)a*a%mod;
        b>>=1;
    }
    return r;
}
```

Assumes nonnegative base and exponent, positive modulus, and a compiler supporting `__int128`.

The exponent has been reduced to its binary administrative structure.

### Extended Euclid

```cpp
ll egcd(ll a,ll b,ll& x,ll& y) {
    if (!b) {
        x=1; y=0;
        return a;
    }
    ll g=egcd(b,a%b,y,x);
    y-=a/b*x;
    return g;
}
```

For nonnegative inputs and representable coefficient arithmetic, returns g such that `ax+by=g=gcd(a,b)`.

The algorithm has not merely supplied an answer.

It has supplied evidence.

### Linear sieve

```cpp
vector<int> lp(n+1),pr;

for (int i=2; i<=n; ++i) {
    if (!lp[i]) lp[i]=i,pr.push_back(i);
    for (int p:pr) {
        if (p>lp[i] || 1LL*i*p>n) break;
        lp[i*p]=p;
    }
}
```

Each composite is assigned its smallest prime factor through one relevant inner-loop update.

The ordinary sieve was already fast.

We have nevertheless improved its asymptotic credentials.

## XIX. Polynomial Algorithms: Multiplication Has Become Geometry

| Algorithm | Description |
|---|---|
| Naive convolution | Every coefficient would like to meet every other coefficient. |
| Karatsuba | Four recursive multiplications have been reduced to three through algebraic manipulation. |
| Toom–Cook | Multiplication has acquired evaluation and interpolation stages. |
| FFT | Polynomial multiplication has become a discussion about complex numbers. |
| NTT | Polynomial multiplication has become a discussion about modular roots of unity. |
| FWT | Convolution has acquired bitwise organizational rules. |
| Newton iteration | Double the precision of our approximation through repeated mathematical reconsideration. |
| Formal power series inversion | An infinite algebraic object has been placed on a finite coefficient budget. |
| Multipoint evaluation | Many polynomial evaluations have agreed to share intermediate work. |
| Berlekamp–Massey | Your sequence has been investigated for an underlying linear recurrence. |
| Kitamasa | The recurrence's distant future has been calculated through polynomial reduction. |

### Iterative NTT

```cpp
const int MOD=998244353,G=3;

void ntt(vector<int>& a,bool inv) {
    int n=a.size();

    for (int i=1,j=0; i<n; ++i) {
        int b=n>>1;
        for (;j&b;b>>=1) j^=b;
        j^=b;
        if (i<j) swap(a[i],a[j]);
    }

    for (int len=2; len<=n; len<<=1) {
        int w0=power(G,(MOD-1)/len,MOD);
        if (inv) w0=power(w0,MOD-2,MOD);

        for (int i=0; i<n; i+=len) {
            ll w=1;
            for (int j=0; j<len/2; ++j) {
                int u=a[i+j];
                int v=w*a[i+j+len/2]%MOD;
                a[i+j]=(u+v)%MOD;
                a[i+j+len/2]=(u-v+MOD)%MOD;
                w=w*w0%MOD;
            }
        }
    }

    if (inv) {
        ll z=power(n,MOD-2,MOD);
        for (int& x:a) x=x*z%MOD;
    }
}
```

Requires a positive power-of-two length no larger than 2²³ and normalized modular coefficients. Uses the modular exponentiation function from the preceding section.

To multiply polynomials, pad both to a sufficient common length, transform, multiply pointwise, and inverse-transform.

Complexity: O(n log n).

998244353 is not merely a prime.

It is a professional relationship.

### The FFT versus NTT dispute

**FFT:** We can multiply these polynomials efficiently using complex arithmetic.

**NTT:** I would prefer exact modular arithmetic.

**FFT:** Your modulus has requirements.

**NTT:** Your rounding error has consequences.

**Competitive programmer:** The problem conveniently uses 998244353.

Both departments have been dismissed.

## XX. Linear Algebra: Gaussian Administration

| Algorithm | Description |
|---|---|
| Gaussian elimination | Your equations have been systematically deprived of redundant variables. |
| Gauss–Jordan | We would like the administrative simplification to continue until the matrix is especially convenient. |
| LU decomposition | The matrix has been divided into triangular responsibilities. |
| Matrix exponentiation | A linear transformation has acquired binary exponentiation. |
| XOR basis | Linear algebra has migrated to the field with two elements. |
| Strassen | Matrix multiplication has exchanged one multiplication for additional arithmetic and complexity. |
| Freivalds | Verify matrix multiplication without repeating the entire multiplication. Probability has accepted a small responsibility. |

### XOR basis

```cpp
ull b[64]={};

void insert(ull x) {
    for (int i=63; i>=0; --i) {
        if (!(x>>i&1)) continue;
        if (!b[i]) {
            b[i]=x;
            return;
        }
        x^=b[i];
    }
}

ull maximum() {
    ull x=0;
    for (int i=63; i>=0; --i)
        x=max(x,x^b[i]);
    return x;
}
```

Assumes `ull` is an unsigned 64-bit integer.

Your subset-XOR problem has become Gaussian elimination over GF(2).

The matrix is stored in sixty-four machine words.

The hardware has been remarkably cooperative.

## XXI. Computational Geometry: Floating-Point Disagreements

| Algorithm | Description |
|---|---|
| Orientation test | Determine which side of this directed line the point has chosen. |
| Segment intersection | Two geometric arrangements may have incompatible territorial claims. |
| Convex hull | Place a conceptual rubber band around the relevant points. |
| Graham scan | Geometry has acquired an angular ordering and a stack. |
| Andrew's monotone chain | The convex hull has been divided into upper and lower administrative boundaries. |
| Rotating calipers | A convex polygon has been assigned coordinated moving pointers. |
| Closest pair | Divide and conquer has developed spatial awareness. |
| Half-plane intersection | Every inequality has claimed a portion of the plane. |
| Voronoi diagram | Every location has been assigned its nearest representative. |
| Delaunay triangulation | The Voronoi diagram has acquired a geometrically useful dual. |
| Minkowski sum | Two shapes have combined their possible positional arrangements. |
| Pick's theorem | Polygon area has been calculated through lattice-point accounting. |

### Orientation

```cpp
using P=pair<ll,ll>;

__int128 cross(P a,P b,P c) {
    return ((__int128)b.first-a.first)*
           ((__int128)c.second-a.second)
         - ((__int128)b.second-a.second)*
           ((__int128)c.first-a.first);
}
```

Positive means counterclockwise, negative means clockwise, and zero means collinear.

Assumes coordinate differences and products fit the widened arithmetic.

Computational geometry frequently begins by avoiding division.

This is an excellent policy.

### Convex hull

```cpp
vector<P> hull(vector<P> p) {
    sort(p.begin(),p.end());
    p.erase(unique(p.begin(),p.end()),p.end());
    if (p.size()<2) return p;

    vector<P> h;
    for (P x:p) {
        while (h.size()>1 &&
               cross(h[h.size()-2],h.back(),x)<=0)
            h.pop_back();
        h.push_back(x);
    }

    int k=h.size();
    for (int i=(int)p.size()-2; i>=0; --i) {
        while ((int)h.size()>k &&
               cross(h[h.size()-2],h.back(),p[i])<=0)
            h.pop_back();
        h.push_back(p[i]);
    }

    h.pop_back();
    return h;
}
```

Returns the extreme hull vertices, excluding intermediate collinear boundary points.

Complexity: O(n log n).

The monotonic stack has returned with coordinates.

## XXII. Randomized Algorithms: Probability Has Signed the Contract

| Technique | Description |
|---|---|
| Monte Carlo | The algorithm has a bounded probability of providing an incorrect result. |
| Las Vegas | The answer will be correct. The execution time has probabilistic arrangements. |
| Randomized quicksort | The input is not permitted to choose our pivot strategy deterministically. |
| Randomized hashing | Equality has been replaced by an extremely convincing approximation. |
| Treap | A binary search tree has assigned management positions randomly. |
| Reservoir sampling | Select a uniform sample without knowing how many applicants will arrive. |
| Randomized incremental construction | Geometry would like its input order randomized. |
| Simulated annealing | Your optimization algorithm has become thermodynamically emotional. |
| Random restart | The previous local optimum was disappointing. Begin somewhere else. |

### Reservoir sampling

```cpp
int chosen=-1;
for (int i=0; i<n; ++i)
    if (uniform_int_distribution<int>(0,i)(rng)==0)
        chosen=i;
```

Each item has equal probability of being selected.

The algorithm remembers one applicant.

It has nevertheless treated every applicant fairly.

### Randomized hashing

The programmer would like expected constant-time dictionary operations.

The input generator has developed a detailed understanding of the default hash implementation.

The programmer has introduced a randomized hash.

The hash is not a cryptographic authentication mechanism.

It is a defensive engineering arrangement for the relevant computational model.

## XXIII. Meet in the Middle: Exponential Compromise

When n is approximately forty, the naive subset enumeration is frequently too expensive.

The competitive programmer divides the input into two halves.

Each half contains approximately twenty elements.

The two exponential computations have become substantially more affordable.

```cpp
vector<ll> sums(vector<ll> a) {
    vector<ll> s={0};
    for (ll x:a) {
        int k=s.size();
        for (int i=0; i<k; ++i)
            s.push_back(s[i]+x);
    }
    return s;
}
```

For subset sum, generate the sums of both halves, sort one collection, and binary-search for the required complement of each sum in the other collection.

Typical complexity: O(n·2^(n/2)).

The exponential function has not become polynomial.

We have simply negotiated a much more respectable exponent.

## XXIV. Game Theory: Your Opponent Is Inconveniently Competent

| Concept | Description |
|---|---|
| Minimax | Assume your opponent will make the decision you least appreciate. |
| Alpha-beta pruning | Certain branches cannot affect the final decision. Stop investigating. |
| Nim | Several piles have been subjected to XOR-based diplomacy. |
| Sprague–Grundy theorem | Impartial games have acquired equivalent Nim identities. |
| Mex | Find the smallest nonnegative integer not currently represented. |
| Winning state | At least one move transfers the inconvenience to your opponent. |
| Losing state | Every legal move transfers the advantage to your opponent. |
| Retrograde analysis | Begin with established outcomes and propagate the consequences backward. |

### Grundy numbers on a DAG

```cpp
int grundy(int u) {
    if (dp[u]!=-1) return dp[u];

    vector<bool> seen(g[u].size()+1);
    for (int v:g[u]) {
        int x=grundy(v);
        if (x<(int)seen.size()) seen[x]=true;
    }

    int x=0;
    while (seen[x]) ++x;
    return dp[u]=x;
}
```

Assumes a finite acyclic impartial normal-play game graph and memoization initialized to -1.

The XOR of independent component Grundy numbers determines whether the combined position is winning.

The game has been reduced to arithmetic.

The original story about two players moving magical stones was unnecessary.

## XXV. Computational Complexity: Your Problem May Be Fundamentally Unreasonable

| Class or concept | Description |
|---|---|
| P | We can solve the decision problem in polynomial time. |
| NP | We can verify suitable yes-certificates in polynomial time. |
| co-NP | The complement belongs to NP. |
| NP-hard | Your problem is at least as difficult as every problem in NP under the relevant reductions. |
| NP-complete | Your problem has satisfied both NP membership and NP-hardness requirements. |
| PSPACE | Polynomial memory has been granted an extensive computational budget. |
| EXPTIME | The computational budget has become exponential. |
| Undecidable | No algorithm solves every instance under the specified computational model. |
| FPT | The exponential inconvenience has been isolated into a parameter. |
| Approximation algorithm | Exact optimality has been exchanged for a provable quality guarantee. |
| Heuristic | We have developed a promising method without the same guarantee. |
| Reduction | Your problem has been disguised as someone else's problem. |

### P versus NP

Humanity has developed an extraordinary collection of sophisticated algorithms.

It remains unknown whether every decision problem with efficiently verifiable yes-certificates also admits an efficient deterministic solution.

The competitive programmer has examined the constraints.

n ≤ 20.

The theoretical crisis has been deferred.

## XXVI. Algorithm Selection by Constraints

These are approximate competitive programming heuristics, not formal execution-time guarantees.

| Input size | Recurring suspicion |
|---|---|
| n ≤ 10 | Permutations, exhaustive search, backtracking. |
| n ≤ 20 | Bitmask DP, subset enumeration. |
| n ≤ 25 | Carefully optimized exponential algorithms. |
| n ≤ 40 | Meet in the middle. |
| n ≤ 100 | Cubic DP, Floyd–Warshall. |
| n ≤ 500 | Cubic algorithms with considerable attention to constants. |
| n ≤ 2,000 | Quadratic DP. |
| n ≤ 10,000 | Quadratic may be questionable. Investigate. |
| n ≤ 100,000 | O(n√n), O(n log² n), or better. |
| n ≤ 1,000,000 | O(n log n) or linear. |
| n ≤ 10⁷ | Linear, with memory and constant-factor concerns. |
| n ≤ 10⁹ | Logarithmic methods, arithmetic, implicit representations. |
| n ≤ 10¹⁸ | Number theory, digit DP, binary exponentiation, mathematical observations. |

### The suspicious constraints

The problem provides n ≤ 200,000.

Your solution is quadratic.

The intended observation is somewhere.

You have read the statement seven times.

The observation remains somewhere.

## XXVII. Implementation Optimizations: The Constants Have Returned

| Technique | Description |
|---|---|
| Cache locality | Related data should occupy nearby physical accommodation. |
| Flat arrays | Pointer chasing has been administratively discouraged. |
| Structure of arrays | Fields have been organized according to their access patterns. |
| Bit packing | Memory has been subjected to more efficient occupancy regulations. |
| SIMD | Several values have agreed to undergo the same operation. |
| Branch elimination | The processor has been relieved of certain speculative responsibilities. |
| Fast I/O | Input parsing should not become the dominant algorithm. |
| Preallocation | We would prefer not to repeatedly renegotiate storage. |
| Memory pool | Allocations have acquired a communal management arrangement. |
| Iterative DFS | The operating system's call-stack allowance has been deemed insufficient. |
| Coordinate compression | Numerical magnitude has been replaced by relative position. |
| Lazy initialization | We will initialize only the states that become relevant. |

The programmer has improved their algorithm from O(n²) to O(n log n).

It still receives TLE.

They replace a tree-based map with a flat array.

Accepted.

The processor has been requesting attention throughout the entire discussion.

## XXVIII. Algorithmic Proofs: Administrative Evidence

| Proof technique | Description |
|---|---|
| Induction | Establish the initial arrangement. Demonstrate that the arrangement preserves itself. |
| Loop invariant | Something remains true despite the programmer repeatedly modifying everything. |
| Exchange argument | Replace your decision with mine without worsening the solution. |
| Contradiction | Assume the opposing interpretation. Investigate its unacceptable consequences. |
| Potential method | Assign mathematical debt to operations and demonstrate that the debt remains controlled. |
| Accounting method | Cheap operations have been charged extra to finance expensive operations. |
| Probabilistic method | A suitable object must exist because the probability of its existence is positive. |
| Reduction | Correctness has been transferred from a previously understood problem. |
| Cut argument | Investigate the boundary between two sets. |
| Extremal argument | Select the most extreme counterexample and make its existence administratively impossible. |

### The editorial proof

It is easy to see that the optimal split points are monotonic.

The remainder follows immediately.

The reader has spent forty minutes investigating the word "easy."

## XXIX. The Algorithmic Problem-Solving Pipeline

1. Read the statement.
2. Ignore the story.
3. Read the constraints.
4. Identify the mathematical object.
5. Discover a naive solution.
6. Identify the repeated work.
7. Attempt to eliminate the repeated work.
8. Discover an invariant.
9. Prove the invariant.
10. Select an appropriate data structure.
11. Implement the algorithm.
12. Generate counterexamples.
13. Discover that the invariant was incomplete.
14. Return to step eight.
15. Submit.
16. Discover an unrelated integer overflow.

The algorithm was correct.

The program was not.

These are different achievements.

## XXX. Algorithmic Failure Modes

| Failure | Description |
|---|---|
| Incorrect greedy choice | Local confidence was mistaken for global correctness. |
| Missing DP state | The future required information that the past discarded. |
| Excessive DP state | The past retained information that the future did not require. |
| Invalid binary search predicate | The search space has declined to be monotone. |
| Incorrect graph model | We have efficiently solved a different problem. |
| Invalid shortest-path assumption | An edge weight has violated the algorithm's contractual requirements. |
| Hash collision | Two distinct objects have acquired the same administrative identity. |
| Floating-point error | Mathematical equality has encountered finite representation. |
| Integer overflow | The mathematical integer has exceeded its physical accommodation. |
| Incorrect complexity analysis | The inner loop had additional ambitions. |
| Recursion depth | The algorithm has exceeded the operating system's patience. |
| Off-by-one error | The boundary has been assigned to the wrong jurisdiction. |
| Missing initialization | A previous test case has retained political influence. |
| Wrong tie-breaking | Two equally good decisions were not equally useful later. |

## XXXI. The Fundamental Laws of Algorithms

**First law:** An algorithm is not correct merely because its implementation passes the samples.

**Second law:** An asymptotic improvement does not guarantee a practical improvement at every input size.

**Third law:** Every sufficiently sophisticated greedy algorithm requires a proof that is less obvious than its implementation.

**Fourth law:** The difficult part of dynamic programming is deciding what to remember.

**Fifth law:** The difficult part of binary search is deciding what question to ask.

**Sixth law:** The difficult part of graph algorithms is frequently constructing the correct graph.

**Seventh law:** A nested loop is not necessarily quadratic.

**Eighth law:** A recursive function is not necessarily exponential.

**Ninth law:** An algorithm with logarithmic complexity may still perform an unreasonable amount of work inside each logarithmic step.

**Tenth law:** Every sufficiently difficult tree problem eventually becomes an array problem, a decomposition problem, or both.

**Eleventh law:** Every sufficiently ambitious range-query algorithm eventually develops an offline alternative.

**Twelfth law:** Every sufficiently structured DP recurrence eventually attracts someone with a convex hull.

**Thirteenth law:** A mathematical optimization is only applicable when its mathematical assumptions are satisfied.

**Fourteenth law:** The amortized bound is a property of the sequence, not a promise concerning every individual operation.

**Fifteenth law:** Expected complexity requires an appropriate probabilistic model.

**Sixteenth law:** A proof of correctness does not prove that the implementation corresponds to the proof.

**Seventeenth law:** The fastest operation is frequently the operation whose result was already known.

**Eighteenth law:** The most effective optimization is frequently a better mathematical representation of the problem.

**Nineteenth law:** Coordinate compression preserves order. It does not preserve distance.

**Twentieth law:** A modular inverse is a privilege, not an entitlement.

**Twenty-first law:** The residual graph remembers that previous decisions can be reconsidered.

**Twenty-second law:** Floating-point arithmetic is not real-number arithmetic with a slightly unusual syntax.

**Twenty-third law:** The input constraints are part of the problem statement, not decorative metadata.

**Twenty-fourth law:** The editorial's solution is obvious only after the editorial has explained it.

**Twenty-fifth law:** Every sufficiently advanced algorithm can be made incorrect by using the wrong integer type.

**Twenty-sixth law:** The optimal solution is frequently substantially simpler than the first complicated solution that almost works.

**Twenty-seventh law:** The existence of an advanced algorithm does not imply that the problem requires it.

**Twenty-eighth law:** Sometimes the intended solution really is a mathematical observation.

**Twenty-ninth law:** Sometimes the intended solution really is brute force.

**Thirtieth law:** Read the constraints again.

---

Humanity has developed algorithms capable of solving enormous graph problems, multiplying polynomials in nearly linear time, reasoning about formal languages, optimizing resource allocation, and compressing exponential search spaces through mathematical insight.

We have developed dynamic programming, computational geometry, amortized analysis, algebraic transformations, randomized algorithms, and sophisticated decomposition techniques.

And yet, somewhere, a competitive programmer has implemented an offline algorithm combining coordinate compression, parallel binary search, a rollback DSU, and divide and conquer over time.

The implementation is 240 lines.

The complexity is acceptable.

The proof is convincing.

The submission passes.

The programmer opens the editorial.

> Sort the array.
>
> The answer is the median.

*Problem. Overengineered.*

*Observation. Missed.*

*Rating. Decreased.*
