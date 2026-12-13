---
title: Data Structures, but Dysfunctional
date: 2026-12-06
description: An unnecessarily disrespectful investigation into the organizational habits of information.
tags: data structures, competitive programming, humor
series: computing-but-disrespectful
---

*An unnecessarily disrespectful investigation into the organizational habits of information.*

A data structure is a method of organizing information to facilitate particular operations.

Different organizations provide different performance characteristics.

Some provide efficient insertion.

Some provide efficient retrieval.

Some provide efficient modification.

Some provide all three, provided the programmer is willing to implement an obscure mathematical invariant discovered in 1985.

The programmer would like to store several integers.

The integers have acquired an administrative hierarchy.

## I. The Major Organizational Institutions

| Data structure | Description |
|---|---|
| Array | Contiguous territory. Know your boundaries. |
| Dynamic array | Your initial estimate of the required accommodation was incorrect. |
| Linked list | Cache misses with interpersonal relationships. |
| Doubly linked list | Cache misses with reciprocal interpersonal relationships. |
| Circular linked list | Nobody has accepted responsibility for being the last element. |
| Stack | The most recent problem must be resolved first. |
| Queue | Your problems will be addressed in the order received. |
| Deque | Management has opened a second entrance. |
| Priority queue | Some problems are administratively more important than others. |
| Hash table | Your identity has been reduced to a numerical approximation. |
| Binary search tree | Every employee has an opinion about where you belong. |
| Balanced BST | Management has introduced organizational stability requirements. |
| Trie | Your identity has been investigated one character at a time. |
| Fenwick tree | Binary representation has acquired accounting responsibilities. |
| Segment tree | Divide and conquer has become a permanent institution. |
| Sparse table | We have exchanged memory for the privilege of never updating anything. |
| Disjoint sparse table | Associativity is sufficient. Idempotence has been dismissed. |
| Treap | Management positions have been assigned randomly. |
| Splay tree | Frequently visited employees have been promoted. |
| Wavelet tree | Your array has acquired a hierarchy of numerical jurisdictions. |
| Li Chao tree | Lines are competing for regional authority. |
| Link-cut tree | Your forest has acquired dynamic organizational restructuring. |
| Persistent tree | Every historical administration remains accessible. |
| Bloom filter | Probably yes. Definitely no. |
| HyperLogLog | We don't remember who attended, but we have a respectable estimate of attendance. |

The ideal data structure provides constant-time operations, minimal memory consumption, excellent cache locality, and a simple implementation.

The ideal data structure is frequently an array.

Unfortunately, the problem requires something else.

## II. Arrays: Property Ownership with Integer Addresses

An array stores elements in contiguous memory.

Given an appropriate base address and element size, accessing an element requires relatively straightforward address arithmetic.

This is one of the most successful arrangements in computing.

| Concept | Description |
|---|---|
| Index | Your element has acquired a numerical address. |
| Zero indexing | The first element is number zero. This is not negotiable. |
| One indexing | The first element is number one. Fenwick tree users have opinions. |
| Bounds checking | Your address must belong to the applicable territory. |
| Static array | Accommodation was established in advance. |
| Dynamic array | Accommodation may be renegotiated. |
| Multidimensional array | Your numerical addresses have acquired additional dimensions. |
| Row-major order | Rows have priority in the physical accommodation arrangement. |
| Column-major order | Fortran has entered the conversation. |
| Stride | Consecutive logical elements need not be physical neighbors. |
| Slice | You have been granted access to a portion of someone else's territory. |
| Span | A non-owning view with explicit geographical boundaries. |

### Flattening a matrix

```cpp
vector<int> a(n*m);

auto at = [&](int i,int j)->int& {
    return a[i*m+j];
};
```

One allocation.

Predictable memory layout.

No collection of separately allocated rows.

The cache is experiencing an unusually productive afternoon.

### The multidimensional vector

```cpp
vector<vector<vector<int>>> dp;
```

The programmer has described a three-dimensional mathematical object.

The allocator has received a substantial collection of independent administrative requests.

These are not necessarily the same thing.

## III. Dynamic Arrays: The Accommodation Crisis

`std::vector` provides contiguous storage with dynamic capacity.

When the current capacity becomes insufficient, the vector may allocate new storage and relocate its elements.

| Operation | Description |
|---|---|
| `push_back` | Another resident has arrived. |
| `emplace_back` | Construct the resident directly in the available accommodation. |
| `pop_back` | The most recent resident has been dismissed. |
| `reserve` | We anticipate additional residents. Prepare accommodation. |
| `resize` | The official population has changed. |
| `size` | Current population. |
| `capacity` | Current accommodation allowance. |
| `shrink_to_fit` | We would like to surrender some unused accommodation, if convenient. |
| Reallocation | Everyone has moved. Previous addresses may be invalid. |
| Iterator invalidation | Your directions describe a historical arrangement. |

### Amortized insertion

A geometrically growing dynamic array occasionally performs a linear-time relocation.

Over a sequence of insertions, the total relocation work remains linear.

The expensive operation has been financed by the preceding inexpensive operations.

This is amortized analysis.

The individual insertion that triggers reallocation is not particularly comforted by the proof.

### The classic invalidation problem

```cpp
vector<int> v={1,2,3};
int* p=&v[0];

v.push_back(4);

// p may no longer be valid.
```

The pointer remembers where the element lived.

The element may have moved.

The pointer was not invited to the relocation meeting.

### `vector<bool>`

```cpp
vector<bool> v(100);
```

The programmer requested a vector of Boolean values.

The standard library supplied a specialized bit-packed container whose element access uses proxy objects rather than ordinary `bool&` references.

Memory efficiency has been achieved.

Generic programming has acquired additional paperwork.

## IV. Linked Lists: Distributed Residential Infrastructure

| Structure | Description |
|---|---|
| Singly linked list | Everyone knows who comes next. |
| Doubly linked list | Everyone also knows who came before. |
| Circular list | The organizational chart has no terminal department. |
| Intrusive list | The employees contain their own organizational paperwork. |
| XOR linked list | Two relationships have been compressed into one numerical arrangement, at considerable portability expense. |
| Skip list | Certain employees have been granted express transportation privileges. |
| Unrolled linked list | Linked lists have acknowledged the existence of cache lines. |

### The theoretical argument

Insertion into a linked list is constant time when the relevant position is already known.

Finding that position may require linear time.

Each traversal may involve unpredictable memory accesses.

The nodes may require separate allocations.

The array moves several hundred integers using optimized contiguous memory operations.

The linked list loses.

The asymptotic analysis was not incorrect.

It was answering a different question.

### Array-backed linked list

```cpp
vector<int> prv(n),nxt(n);

void erase(int x) {
    if (prv[x]!=-1) nxt[prv[x]]=nxt[x];
    if (nxt[x]!=-1) prv[nxt[x]]=prv[x];
}
```

Initialize the neighbor indices and maintain any required head and tail separately.

The linked list has retained its organizational flexibility while surrendering its allocation ambitions.

Competitive programmers approve.

## V. Stacks, Queues, and Deques: Administrative Scheduling

| Structure | Description |
|---|---|
| Stack | Last in, first out. Your oldest problems remain underneath the new ones. |
| Queue | First in, first out. Bureaucratically fair. |
| Deque | Both ends have accepted responsibility. |
| Circular buffer | The storage has become reusable through modular arithmetic. |
| Monotonic stack | Inferior historical candidates have been dismissed. |
| Monotonic deque | Inferior candidates and expired candidates have both been dismissed. |
| Priority queue | Arrival order has been overruled by importance. |

### Sliding-window maximum

```cpp
deque<int> q;

for (int i=0;i<n;++i) {
    while (!q.empty() && q.front()<=i-k)
        q.pop_front();

    while (!q.empty() && a[q.back()]<=a[i])
        q.pop_back();

    q.push_back(i);

    if (i>=k-1)
        ans[i-k+1]=a[q.front()];
}
```

Assumes `1 <= k <= n`.

Every index enters once and leaves at most once.

The nested loops have once again been acquitted of quadratic complexity.

### Stack versus recursion

A recursive algorithm uses an implicit call stack.

An iterative algorithm may use an explicit stack.

The operating system has assigned the implicit stack a particular resource allowance.

The competitive programmer has discovered that a tree can contain 200,000 vertices arranged in a straight line.

The tree has become a stack-overflow generator.

## VI. Heaps: Management by Numerical Importance

| Heap | Description |
|---|---|
| Binary heap | Management occupies the root of a nearly complete binary hierarchy. |
| d-ary heap | Management has acquired additional direct reports. |
| Binomial heap | Several organizational hierarchies have agreed to merge according to binary arithmetic. |
| Fibonacci heap | Expensive responsibilities have been deferred with sophisticated amortized guarantees. |
| Pairing heap | A comparatively straightforward hierarchy with substantial theoretical intrigue. |
| Leftist heap | One side of the organization has been deliberately kept short. |
| Skew heap | The organization restructures itself without maintaining explicit balance paperwork. |
| Radix heap | Integer priorities have satisfied additional monotonicity requirements. |

### The standard priority queue

```cpp
priority_queue<int> mx;

priority_queue<int,
    vector<int>,
    greater<int>> mn;
```

The default priority queue returns the largest element.

Dijkstra would like the smallest element.

The programmer has submitted the wrong comparator.

The graph has been investigated in an unfortunate order.

### Binary min-heap insertion

```cpp
vector<int> h;

void push(int x) {
    h.push_back(x);
    int i=h.size()-1;

    while (i && h[(i-1)/2]>h[i]) {
        swap(h[i],h[(i-1)/2]);
        i=(i-1)/2;
    }
}
```

The new employee is promoted until the organizational hierarchy becomes acceptable.

### Heap construction

Repeated insertion constructs a heap in O(n log n).

Bottom-up heap construction takes O(n).

Most vertices are near the bottom and have very little distance to travel.

The proof is an exercise in remembering that not everyone occupies the worst possible position.

### The Fibonacci heap experience

Theoretical decrease-key: amortized O(1).

Theoretical delete-min: amortized O(log n).

Practical implementation: substantial.

The programmer uses `priority_queue` with stale entries.

Accepted.

## VII. Hash Tables: Identity Through Numerical Approximation

A hash table maps keys to positions using a hash function and a collision-resolution strategy.

Under appropriate assumptions, operations can take expected constant time.

Those assumptions are doing considerable work.

| Concept | Description |
|---|---|
| Hash function | Your identity has been converted into a number. |
| Collision | Two distinct individuals have received the same administrative identifier. |
| Bucket | Several individuals may share accommodation. |
| Separate chaining | Collisions have been organized into secondary collections. |
| Open addressing | Your intended accommodation is occupied. Find another. |
| Linear probing | Investigate the neighboring accommodation. |
| Quadratic probing | Investigate neighbors according to a more ambitious mathematical schedule. |
| Double hashing | Your relocation strategy has acquired another hash function. |
| Robin Hood hashing | Entries with long probe distances may displace more fortunate entries. |
| Cuckoo hashing | An existing resident may be relocated to accommodate a new arrival. |
| Swiss table | Metadata has been organized for efficient group-based inspection. |
| Load factor | How crowded has the institution become? |
| Rehashing | Everyone has received a new address. |
| Tombstone | A former resident must remain administratively visible. |

### Competitive programming hashing

```cpp
struct chash {
    static ull mix(ull x) {
        x+=0x9e3779b97f4a7c15ULL;
        x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;
        x=(x^(x>>27))*0x94d049bb133111ebULL;
        return x^(x>>31);
    }

    size_t operator()(ull x) const {
        static const ull seed=
            chrono::steady_clock::now()
                .time_since_epoch().count();

        return mix(x+seed);
    }
};

unordered_map<ll,int,chash> mp;
```

A randomized SplitMix64-style hash makes many predictable collision patterns less effective.

It does not provide cryptographic security or an unconditional worst-case constant-time guarantee.

The hash table has acquired a modest amount of defensive uncertainty.

### The map dispute

**`std::map`:** O(log n) operations with ordered keys.

**`std::unordered_map`:** Expected O(1) operations without ordered keys.

**Flat hash table:** Have you considered storing the data somewhere the processor can actually reach efficiently?

**Coordinate compression:** Have you considered not using a map?

## VIII. Balanced Binary Search Trees: Organizational Stability

A binary search tree maintains an ordering invariant.

Without balancing, it can become a linked list with additional pointers.

Balanced trees prevent this organizational collapse through structural constraints or adaptive restructuring.

| Tree | Description |
|---|---|
| Ordinary BST | The organization depends heavily on historical hiring order. |
| AVL tree | Height differences have been placed under strict regulation. |
| Red-black tree | Organizational stability has been encoded using two colors. |
| AA tree | Red-black balancing has undergone simplification. |
| Treap | The organization has delegated management selection to probability. |
| Splay tree | Frequently accessed employees are repeatedly promoted. |
| Scapegoat tree | An imbalanced subtree has been identified as responsible for organizational failure. |
| Weight-balanced tree | Subtree populations determine acceptable structural arrangements. |
| B-tree | Management has acquired many direct reports to reduce expensive storage accesses. |
| B+ tree | Actual records have largely been relocated to the leaves. |

### Rotations

A rotation changes the local shape of a binary search tree without changing its inorder traversal.

The organization has been restructured.

The ordering of the employees remains unchanged.

This is the central diplomatic achievement of balanced search trees.

### The standard library

`std::map` and `std::set` are commonly implemented using red-black trees.

The standard requires relevant complexity and behavioral guarantees, not that particular internal implementation.

The programmer is guaranteed logarithmic lookup.

The programmer is not guaranteed a particular color scheme.

## IX. Treaps: Randomized Management

A treap simultaneously satisfies:

- The binary search tree invariant over keys.
- The heap invariant over priorities.

Random independent priorities produce an expected logarithmic-height structure.

The employees have been ordered by competence.

Management positions have been assigned by lottery.

### Split and merge

```cpp
mt19937_64 rng(
    chrono::steady_clock::now()
        .time_since_epoch().count());

struct Node {
    int key,sz=1;
    ull p=rng();
    Node *l=nullptr,*r=nullptr;

    Node(int x):key(x) {}
};

using T=Node*;

int sz(T t) {
    return t?t->sz:0;
}

void pull(T t) {
    if (t) t->sz=1+sz(t->l)+sz(t->r);
}

void split(T t,int x,T& a,T& b) {
    if (!t) {
        a=b=nullptr;
    } else if (t->key<x) {
        split(t->r,x,t->r,b);
        a=t;
    } else {
        split(t->l,x,a,t->l);
        b=t;
    }
    pull(t);
}

T merge(T a,T b) {
    if (!a || !b) return a?a:b;

    if (a->p>b->p) {
        a->r=merge(a->r,b);
        pull(a);
        return a;
    }

    b->l=merge(a,b->l);
    pull(b);
    return b;
}
```

`split(t,x,a,b)` places keys less than x in a and the remaining keys in b.

`merge(a,b)` requires appropriately ordered key ranges.

### Insertion

```cpp
T insert(T t,int x) {
    T a,b;
    split(t,x,a,b);
    return merge(merge(a,new Node(x)),b);
}
```

The implementation permits duplicate keys.

Memory reclamation has been omitted because the competitive programming process has a conveniently short lifespan.

### The treap's central advantage

Insertion, deletion, range isolation, and several other operations can be expressed through split and merge.

Instead of implementing numerous specialized balancing procedures, the programmer has implemented two structural operations.

This is elegant.

The recursive pointer manipulation is still capable of destroying an afternoon.

## X. Implicit Treaps: The Array Has Become a Tree

An implicit treap uses subtree sizes to determine logical positions instead of storing explicit search keys.

It supports sequence operations that ordinary arrays perform inefficiently.

| Operation | Description |
|---|---|
| Insert at position | A new resident may arrive anywhere. |
| Erase range | A portion of the population has been dismissed. |
| Split by rank | Divide the sequence according to numerical position. |
| Concatenate | Two sequences have established a joint administration. |
| Range reversal | The local organizational hierarchy has been reflected. |
| Range aggregate | The subtree maintains statistical records. |
| Cut and paste | A contiguous region has been relocated without moving every element individually. |

### Implicit split

Using the preceding treap's node structure:

```cpp
void splitk(T t,int k,T& a,T& b) {
    if (!t) {
        a=b=nullptr;
    } else if (sz(t->l)>=k) {
        splitk(t->l,k,a,t->l);
        b=t;
    } else {
        splitk(t->r,k-sz(t->l)-1,t->r,b);
        a=t;
    }
    pull(t);
}
```

This separates the first k elements from the remainder.

The same structural `merge` operation can concatenate sequences, without requiring numerical key ordering in the implicit interpretation.

### Range reversal

Add a Boolean reversal flag to each node.

```cpp
void reverse_node(T t) {
    if (!t) return;
    swap(t->l,t->r);
    t->rev^=1;
}

void push(T t) {
    if (t && t->rev) {
        reverse_node(t->l);
        reverse_node(t->r);
        t->rev=false;
    }
}
```

Call `push` before descending through a node in split or merge.

For an order-sensitive aggregate, maintain the appropriate forward and reversed summaries as well.

To reverse `[l,r)`, isolate the interval using two splits, apply its reversal flag, and merge the pieces.

The array has acquired efficient geographical rearrangement.

The segment tree is reconsidering its career.

## XI. Policy-Based Data Structures: The GNU Expansion Pack

The GNU C++ library provides policy-based data structures beyond the ordinary standard containers.

Competitive programmers are particularly interested in order-statistics trees.

```cpp
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>

using namespace __gnu_pbds;

template<class T>
using ordered_set=tree<
    T,null_type,less<T>,
    rb_tree_tag,
    tree_order_statistics_node_update>;
```

### Operations

```cpp
ordered_set<int> s;

s.insert(10);
s.insert(30);
s.insert(20);

int x=*s.find_by_order(1); // 20
int k=s.order_of_key(25);  // 2
```

| Operation | Description |
|---|---|
| `find_by_order(k)` | Locate the employee with zero-indexed rank k. |
| `order_of_key(x)` | Count the employees strictly below x. |
| `insert` | Introduce a new employee. |
| `erase` | Dismiss an existing employee. |

Check the rank before dereferencing `find_by_order`.

### Duplicate values

```cpp
ordered_set<pair<int,int>> s;
```

Store each value alongside a unique identifier.

The duplicates have been granted separate administrative identities.

### The `less_equal` incident

The programmer wants an ordered multiset.

The programmer replaces `less<T>` with `less_equal<T>`.

The comparator no longer satisfies strict weak ordering.

The data structure has been given an invalid organizational constitution.

Its subsequent behavior is not a supported multiset implementation.

## XII. Fenwick Trees: Binary Accounting

A Fenwick tree maintains partial aggregates associated with binary-indexed intervals.

For sums, it supports point updates and prefix queries in O(log n) using O(n) memory.

It is approximately the smallest implementation capable of making a competitive programmer feel disproportionately clever.

### Standard implementation

```cpp
struct BIT {
    int n;
    vector<ll> t;

    BIT(int n):n(n),t(n+1) {}

    void add(int i,ll x) {
        for (++i;i<=n;i+=i&-i)
            t[i]+=x;
    }

    ll sum(int r) {
        ll ans=0;
        for (;r;r-=r&-r)
            ans+=t[r];
        return ans;
    }

    ll sum(int l,int r) {
        return sum(r)-sum(l);
    }
};
```

Zero-indexed external updates.

Half-open external queries.

One-indexed internal representation.

The public interface has been protected from the internal accounting system.

### `i & -i`

This expression isolates the least significant set bit.

It determines the size of the relevant Fenwick interval and guides traversal through the implicit hierarchy.

The tree has no explicit pointers.

The tree has no explicit nodes beyond the array entries.

The tree is largely an arithmetic agreement.

### Finding the kth element

For nonnegative frequencies, find the smallest zero-indexed position whose inclusive prefix sum is at least k:

```cpp
int kth(ll k) {
    int p=0,step=1;

    while (step<=n/2) step<<=1;

    for (;step;step>>=1) {
        int q=p+step;
        if (q<=n && t[q]<k) {
            p=q;
            k-=t[q];
        }
    }

    return p;
}
```

Requires `1 <= k <= sum(n)` and monotone prefix sums.

This performs a direct O(log n) search.

The alternative of binary-searching over Fenwick queries takes O(log² n).

The extra logarithm has been dismissed through knowledge of the internal representation.

### Two-dimensional Fenwick trees

```cpp
void add(int x,int y,ll v) {
    for (int i=x+1;i<=n;i+=i&-i)
        for (int j=y+1;j<=m;j+=j&-j)
            t[i][j]+=v;
}
```

The accounting department has acquired another dimension.

Memory usage remains a separate concern.

## XIII. Segment Trees: Divide and Conquer with Tenure

A segment tree recursively partitions an interval and maintains information about each partition.

Unlike ordinary divide and conquer, the decomposition remains available for future operations.

The temporary organizational hierarchy has become a permanent institution.

### Iterative segment tree

```cpp
struct Seg {
    int n;
    vector<ll> t;

    Seg(int n):n(n),t(2*n) {}

    void set(int p,ll x) {
        t[p+=n]=x;
        while (p>1) {
            p>>=1;
            t[p]=t[p<<1]+t[p<<1|1];
        }
    }

    ll query(int l,int r) {
        ll ans=0;

        for (l+=n,r+=n;l<r;l>>=1,r>>=1) {
            if (l&1) ans+=t[l++];
            if (r&1) ans+=t[--r];
        }

        return ans;
    }
};
```

Point assignment and half-open range sum queries.

Both operations take O(log n).

The recursive segment tree has been compressed into an array and several bitwise expressions.

### The monoid

A generic segment tree requires an associative combining operation and an identity element.

| Operation | Identity |
|---|---|
| Sum | 0 |
| Product | 1 |
| Minimum | Positive infinity |
| Maximum | Negative infinity |
| XOR | 0 |
| GCD | 0 |
| String concatenation | Empty string |
| Matrix multiplication | Identity matrix |
| Function composition | Identity function |

The segment tree does not require commutativity.

For noncommutative operations, maintain separate left and right accumulators:

```cpp
S query(int l,int r) {
    S a=e(),b=e();

    for (l+=n,r+=n;l<r;l>>=1,r>>=1) {
        if (l&1) a=op(a,t[l++]);
        if (r&1) b=op(t[--r],b);
    }

    return op(a,b);
}
```

Order matters.

The sum segment tree concealed this requirement through the diplomatic convenience of addition.

### Maximum subarray sum

A segment tree node can maintain more than one quantity.

```cpp
struct S {
    ll sum,pre,suf,best;
};

S op(S a,S b) {
    return {
        a.sum+b.sum,
        max(a.pre,a.sum+b.pre),
        max(b.suf,b.sum+a.suf),
        max({a.best,b.best,a.suf+b.pre})
    };
}
```

For the version allowing empty subarrays, initialize a leaf with:

```cpp
{x,max(0LL,x),max(0LL,x),max(0LL,x)}
```

The identity is `{0,0,0,0}`.

Kadane's algorithm has acquired compositional responsibilities.

## XIV. Lazy Propagation: Institutional Procrastination

Ordinary segment trees efficiently update individual positions.

Lazy propagation permits certain range updates by recording their effects at internal nodes and postponing work on descendants.

The institution has acknowledged that not every instruction needs immediate distribution.

### Range addition and range sum

```cpp
struct Lazy {
    int n;
    vector<ll> t,lz;

    Lazy(int n):n(n),t(4*n),lz(4*n) {}

    void apply(int p,int l,int r,ll x) {
        t[p]+=x*(r-l);
        lz[p]+=x;
    }

    void push(int p,int l,int r) {
        if (!lz[p] || r-l==1) return;

        int m=(l+r)/2;
        apply(p*2,l,m,lz[p]);
        apply(p*2+1,m,r,lz[p]);
        lz[p]=0;
    }

    void add(int p,int l,int r,
             int a,int b,ll x) {
        if (b<=l || r<=a) return;

        if (a<=l && r<=b) {
            apply(p,l,r,x);
            return;
        }

        push(p,l,r);
        int m=(l+r)/2;

        add(p*2,l,m,a,b,x);
        add(p*2+1,m,r,a,b,x);

        t[p]=t[p*2]+t[p*2+1];
    }

    ll query(int p,int l,int r,int a,int b) {
        if (b<=l || r<=a) return 0;
        if (a<=l && r<=b) return t[p];

        push(p,l,r);
        int m=(l+r)/2;

        return query(p*2,l,m,a,b)
             + query(p*2+1,m,r,a,b);
    }
};
```

Initialize an all-zero array of positive length.

Call the recursive operations with root arguments `(1,0,n,...)`.

All intervals are half-open.

The aggregate reflects the update immediately.

The descendants receive their instructions only when required.

### The lazy propagation vocabulary

| Concept | Description |
|---|---|
| `apply` | Record the consequences of an instruction. |
| `push` | Inform the subordinates about previously deferred instructions. |
| `pull` | Recalculate management's statistics from subordinate reports. |
| Lazy tag | Outstanding administrative obligations. |
| Tag composition | Several outstanding obligations have been consolidated. |
| Identity tag | No outstanding obligations. |
| Segment length | The number of residents affected by the instruction. |

### The generic lazy segment tree

A generic lazy segment tree involves a monoid of aggregates and a compatible action of update functions.

The update functions must compose correctly.

Their action must respect the aggregate operation.

This is substantially more precise than saying that a segment tree supports arbitrary range updates.

It does not.

### Affine updates

Consider the transformation:

$$
x \mapsto ax+b
$$

For a segment containing k elements with sum s:

$$
s \mapsto as+bk
$$

If f is applied after g:

```cpp
struct F {
    ll a,b;
};

F compose(F f,F g) {
    return {
        f.a*g.a,
        f.a*g.b+f.b
    };
}
```

Apply modular reduction where required.

The order of composition is important.

The programmer has reversed it.

The sample contains only additions.

The sample passes.

## XV. Segment Tree Beats: Management Investigates the Population

Ordinary lazy propagation requires a convenient way to apply an update to a segment's stored aggregate.

Consider:

`a[i] = min(a[i], x)`

A segment's sum alone does not reveal how many elements exceed x or by how much.

The update cannot generally be handled using an ordinary sum and a simple lazy tag.

Segment tree beats maintains additional information to identify circumstances in which the operation becomes cheap.

For range chmin, maintain:

- Maximum value.
- Strict second maximum.
- Number of occurrences of the maximum.
- Segment sum.

If x lies strictly between the second maximum and the maximum, only the maximum-valued elements change.

The sum can therefore be updated without visiting individual leaves.

### Node information

```cpp
struct S {
    ll sum,mx,mx2;
    int cnt;
};

const ll NEG=LLONG_MIN;
```

Use `NEG` as the absent-second-maximum sentinel, outside the supported value domain.

### Combining nodes

```cpp
S op(S a,S b) {
    S c;
    c.sum=a.sum+b.sum;

    if (a.mx==b.mx) {
        c.mx=a.mx;
        c.mx2=max(a.mx2,b.mx2);
        c.cnt=a.cnt+b.cnt;
    } else {
        if (a.mx<b.mx) swap(a,b);

        c.mx=a.mx;
        c.mx2=max(a.mx2,b.mx);
        c.cnt=a.cnt;
    }

    return c;
}
```

A leaf containing x is represented as:

```cpp
{x,x,NEG,1}
```

### Applying chmin

```cpp
void apply(int p,ll x) {
    if (x>=t[p].mx) return;

    t[p].sum-=(t[p].mx-x)*t[p].cnt;
    t[p].mx=x;
}
```

This helper requires `x > t[p].mx2` when a change occurs.

### Propagation

```cpp
void push(int p) {
    apply(p*2,t[p].mx);
    apply(p*2+1,t[p].mx);
}
```

Under the maintained invariants, any child requiring a reduction satisfies the helper's precondition.

### Range chmin

```cpp
void chmin(int p,int l,int r,
           int a,int b,ll x) {
    if (b<=l || r<=a || x>=t[p].mx)
        return;

    if (a<=l && r<=b && x>t[p].mx2) {
        apply(p,x);
        return;
    }

    push(p);
    int m=(l+r)/2;

    chmin(p*2,l,m,a,b,x);
    chmin(p*2+1,m,r,a,b,x);

    t[p]=op(t[p*2],t[p*2+1]);
}
```

Build the tree using the leaf representation and `op`. Range sum queries use the ordinary recursive structure with propagation before descending.

This is the core of a chmin-only beats implementation, assuming representable arithmetic and values strictly above the sentinel.

The complete chmin/chmax/add variant additionally maintains corresponding minimum information and additive tags.

### Why it works

An unsuccessful attempt to apply a beats update at an internal node is not necessarily wasted work.

The resulting descent can reduce the complexity of the value distribution.

Amortized analysis accounts for these structural changes.

The exact bound depends on the supported operation set. The basic range-chmin structure has an O((n+q) log n) total bound for the usual update and query sequence.

The important distinction:

An ordinary lazy segment tree asks whether an operation can be applied to the aggregate.

Segment tree beats asks whether the current distribution of values makes the operation applicable.

The data structure has stopped merely recording information.

It has started investigating its own population.

## XVI. Sparse Tables: Memory in Exchange for Permanence

A sparse table precomputes information for power-of-two intervals.

For an idempotent operation such as minimum, overlapping intervals can be combined without changing the result.

This permits O(1) static range queries after O(n log n) preprocessing.

### Range minimum query

```cpp
int K=__lg(n)+1;
vector<vector<int>> st(K,vector<int>(n));

st[0]=a;

for (int k=1;k<K;++k)
    for (int i=0;i+(1<<k)<=n;++i)
        st[k][i]=min(st[k-1][i],
                     st[k-1][i+(1<<(k-1))]);

auto query=[&](int l,int r) {
    int k=__lg(r-l);
    return min(st[k][l],st[k][r-(1<<k)]);
};
```

Requires positive n and nonempty half-open query intervals.

`__lg` is a GNU extension.

The query combines two intervals that may overlap.

Minimum does not care.

Sum cares considerably.

### Idempotence

An operation is idempotent when:

`op(x,x)=x`

Minimum, maximum, GCD, bitwise AND, and bitwise OR satisfy this property.

Addition does not.

The sparse table has admitted certain operations into its constant-time program.

Addition has been directed to another department.

## XVII. Disjoint Sparse Tables: Addition Would Like a Word

A disjoint sparse table supports static O(1) range queries for arbitrary associative operations, with O(n log n) preprocessing and memory.

Instead of combining overlapping intervals, it constructs appropriate suffix and prefix aggregates around binary partition boundaries.

### Construction

Assume an associative operation `op` over type `S`:

```cpp
int K=n>1?__lg(n-1)+1:0;
vector<vector<S>> t(K,vector<S>(n));

for (int k=0;k<K;++k) {
    int h=1<<k;

    for (int l=0;l<n;l+=2*h) {
        int m=min(l+h,n);
        int r=min(l+2*h,n);

        t[k][m-1]=a[m-1];

        for (int i=m-2;i>=l;--i)
            t[k][i]=op(a[i],t[k][i+1]);

        if (m==r) continue;

        t[k][m]=a[m];

        for (int i=m+1;i<r;++i)
            t[k][i]=op(t[k][i-1],a[i]);
    }
}
```

### Query

```cpp
S query(int l,int r) {
    --r;
    if (l==r) return a[l];

    int k=__lg(l^r);
    return op(t[k][l],t[k][r]);
}
```

Requires a nonempty half-open interval.

The highest differing bit identifies the relevant partition.

The two pieces are disjoint.

Associativity is sufficient.

Idempotence has been dismissed.

### The static sum question

Could you use a disjoint sparse table for range sums?

Yes.

Could you use prefix sums with O(n) preprocessing and memory?

Also yes.

The existence of a more sophisticated data structure is not an obligation to use it.

## XVIII. Square-Root Decomposition: The Negotiated Middle Ground

Square-root decomposition partitions an array into blocks of approximately √n elements.

Many operations can then process complete blocks efficiently while handling boundary elements individually.

| Concept | Description |
|---|---|
| Block | A geographically manageable portion of the population. |
| Block aggregate | Statistical information about the population. |
| Boundary block | Unfortunately, individual inspection is required. |
| Block lazy tag | An instruction applies to everyone in this neighborhood. |
| Rebuild | The neighborhood's records have become outdated. |
| Tuned block size | The theoretical optimum has encountered actual hardware. |

### Range sum with point assignment

```cpp
int B=max(1,(int)sqrt(n));
vector<ll> b((n+B-1)/B);

for (int i=0;i<n;++i)
    b[i/B]+=a[i];

void set(int i,ll x) {
    b[i/B]+=x-a[i];
    a[i]=x;
}

ll query(int l,int r) {
    ll ans=0;

    while (l<r && l%B)
        ans+=a[l++];

    while (l+B<=r) {
        ans+=b[l/B];
        l+=B;
    }

    while (l<r)
        ans+=a[l++];

    return ans;
}
```

Point updates take O(1).

Range queries take O(√n) with the conventional block size.

The segment tree provides a better asymptotic query bound.

The square-root solution has excellent locality, a small implementation, and an absence of recursive administrative procedures.

The benchmark may have opinions.

## XIX. Persistent Data Structures: The Past Has Not Been Deleted

Persistence allows access to historical versions of a data structure after modifications.

| Type | Description |
|---|---|
| Partial persistence | Read the past. Modify only the present. |
| Full persistence | Modify the past and establish alternate timelines. |
| Confluent persistence | Historical timelines may be combined under supported operations. |
| Path copying | Duplicate only the organizational records affected by a change. |
| Structural sharing | Unchanged historical material remains shared. |
| Fat nodes | A node retains several historical values. |
| Version root | An entire historical arrangement has acquired a handle. |

The programmer updates one element.

The data structure remembers the previous universe.

### Persistent segment tree

```cpp
struct Node {
    int l=0,r=0;
    ll sum=0;
};

vector<Node> t(1);

int update(int p,int l,int r,int i,ll x) {
    int q=t.size();
    t.push_back(t[p]);
    t[q].sum+=x;

    if (r-l==1) return q;

    int m=(l+r)/2;

    if (i<m) {
        int c=update(t[q].l,l,m,i,x);
        t[q].l=c;
    } else {
        int c=update(t[q].r,m,r,i,x);
        t[q].r=c;
    }

    return q;
}

ll query(int p,int l,int r,int a,int b) {
    if (!p || b<=l || r<=a) return 0;
    if (a<=l && r<=b) return t[p].sum;

    int m=(l+r)/2;

    return query(t[p].l,l,m,a,b)
         + query(t[p].r,m,r,a,b);
}
```

Node zero represents an empty subtree.

Each point addition creates O(log n) new nodes.

The previous root remains valid.

```cpp
root[0]=0;

for (int i=0;i<n;++i)
    root[i+1]=update(root[i],0,V,a[i],1);
```

Here the value domain is `[0,V)`, and each root represents the frequency distribution of an array prefix.

### Range kth-smallest

```cpp
int kth(int a,int b,int l,int r,ll k) {
    if (r-l==1) return l;

    int m=(l+r)/2;
    ll cnt=t[t[b].l].sum-t[t[a].l].sum;

    if (k<=cnt)
        return kth(t[a].l,t[b].l,l,m,k);

    return kth(t[a].r,t[b].r,m,r,k-cnt);
}
```

Given roots `root[L]` and `root[R]`, this returns the kth-smallest value in `[L,R)`, with one-indexed k.

Requires valid frequency differences and a valid rank.

The array interval has become the difference between two historical statistical universes.

The [filesystem installment](filesystems-but-existential.html) would like to discuss snapshots again.

## XX. Rollback DSU: Reversible Corporate Mergers

Ordinary disjoint set union uses path compression and union by size or rank.

Path compression modifies potentially many parent pointers during a find operation.

This makes straightforward rollback inconvenient.

A rollback DSU typically uses union by size without path compression and records successful modifications.

### Implementation

```cpp
struct DSU {
    vector<int> p;
    vector<pair<int,int>> hist;
    int comps;

    DSU(int n):p(n,-1),comps(n) {}

    int find(int x) {
        while (p[x]>=0) x=p[x];
        return x;
    }

    int snap() {
        return hist.size();
    }

    bool unite(int a,int b) {
        a=find(a);
        b=find(b);

        if (a==b) return false;
        if (p[a]>p[b]) swap(a,b);

        hist.emplace_back(a,p[a]);
        hist.emplace_back(b,p[b]);

        p[a]+=p[b];
        p[b]=a;
        --comps;

        return true;
    }

    void rollback(int s) {
        while ((int)hist.size()>s) {
            auto [b,pb]=hist.back();
            hist.pop_back();

            auto [a,pa]=hist.back();
            hist.pop_back();

            p[a]=pa;
            p[b]=pb;
            ++comps;
        }
    }
};
```

Snapshots must come from `snap()` and belong to the current rollback history.

Find and union take O(log n) worst-case time.

Undoing one successful union takes O(1).

Management has retained the paperwork necessary to reverse its mergers.

### Offline dynamic connectivity

Suppose edges are added and removed over time.

Ordinary DSU cannot efficiently delete arbitrary edges.

Instead:

1. Determine the time intervals during which each edge exists.
2. Insert each interval into a segment tree over time.
3. Traverse the time segment tree.
4. Apply the edges associated with the current node.
5. Answer queries at leaves.
6. Roll back when leaving the node.

```cpp
void dfs(int p,int l,int r) {
    int s=uf.snap();

    for (auto [u,v]:edges[p])
        uf.unite(u,v);

    if (r-l==1) {
        answer(l);
    } else {
        int m=(l+r)/2;
        dfs(p*2,l,m);
        dfs(p*2+1,m,r);
    }

    uf.rollback(s);
}
```

An edge deletion problem has become an insertion-only problem through a reinterpretation of time.

The segment tree is no longer storing array statistics.

It is managing historical reality.

## XXI. Wavelet Trees: Numerical Jurisdictions

A wavelet tree recursively partitions elements according to their values while preserving enough information about their original positions to answer range queries.

It supports operations such as:

| Operation | Description |
|---|---|
| Range kth | Identify the employee with a particular numerical rank inside a neighborhood. |
| Range count | Count residents satisfying a value restriction. |
| Rank | How many occurrences of this value precede this position? |
| Quantile | Determine the relevant statistical boundary. |
| Range frequency | How often does this value appear in this geographical interval? |

The segment tree ordinarily partitions positions.

The wavelet tree partitions values while retaining positional information.

This distinction is the entire architectural idea.

### Compact wavelet tree

```cpp
struct WT {
    int lo,hi;
    vector<int> p;
    WT *l=nullptr,*r=nullptr;

    WT(vector<int> a,int lo,int hi)
        :lo(lo),hi(hi) {

        if (lo==hi || a.empty()) return;

        int m=lo+(hi-lo)/2;
        vector<int> x,y;

        p.push_back(0);

        for (int v:a) {
            p.push_back(p.back()+(v<=m));

            if (v<=m) x.push_back(v);
            else y.push_back(v);
        }

        if (!x.empty()) l=new WT(move(x),lo,m);
        if (!y.empty()) r=new WT(move(y),m+1,hi);
    }

    int kth(int a,int b,int k) {
        if (lo==hi) return lo;

        int x=p[a],y=p[b];
        int cnt=y-x;

        if (k<=cnt)
            return l->kth(x,y,k);

        return r->kth(a-x,b-y,k-cnt);
    }
};
```

Assumes a valid integer value domain and representable midpoint arithmetic.

Queries use half-open intervals and one-indexed ranks.

Coordinate compression is useful for reducing the value domain.

Construction and query complexity are O(n log V) and O(log V), respectively, for domain size V.

### Wavelet matrix

A wavelet matrix reorganizes related partition information into level-wise structures.

It avoids the ordinary pointer-based tree layout and is particularly attractive for succinct representations and practical memory locality.

The wavelet tree has reconsidered its physical accommodation.

### Persistent segment tree versus wavelet tree

| Concern | Persistent segment tree | Wavelet tree/matrix |
|---|---|---|
| Primary organization | Historical frequency distributions | Hierarchical value partitions |
| Static range kth | Supported | Supported |
| Versioned updates | Natural with path copying | Requires more specialized machinery |
| Compact static representation | Often relatively node-heavy | Can be highly compact |
| Conceptual appeal | Alternate timelines | Numerical geography |

Both can solve the same familiar static range-order-statistics problem.

The competitive programmer chooses whichever implementation they can remember under pressure.

## XXII. Li Chao Trees: Territorial Disputes Between Lines

A Li Chao tree maintains a collection of functions, commonly lines, and answers minimum or maximum queries at specified coordinates.

Two distinct lines intersect at most once.

This property permits the tree to retain a suitable line at each node and recursively handle the region where another line may be preferable.

### Minimum Li Chao tree

```cpp
struct Line {
    ll m,b;

    __int128 eval(ll x) const {
        return (__int128)m*x+b;
    }
};

struct LC {
    Line f;
    LC *l=nullptr,*r=nullptr;

    LC(Line f):f(f) {}
};

void add(LC*& t,ll l,ll r,Line f) {
    if (!t) {
        t=new LC(f);
        return;
    }

    ll m=l+(r-l)/2;

    bool a=f.eval(l)<t->f.eval(l);
    bool b=f.eval(m)<t->f.eval(m);

    if (b) swap(f,t->f);
    if (l==r) return;

    if (a!=b)
        add(t->l,l,m,f);
    else
        add(t->r,m+1,r,f);
}
```

This implementation uses an inclusive integer coordinate domain `[l,r]`.

Assume the domain width fits in `ll`.

### Query

```cpp
const __int128 INF128=(__int128)1<<126;

__int128 query(LC* t,ll l,ll r,ll x) {
    if (!t) return INF128;

    __int128 ans=t->f.eval(x);
    if (l==r) return ans;

    ll m=l+(r-l)/2;

    if (x<=m)
        return min(ans,query(t->l,l,m,x));

    return min(ans,query(t->r,m+1,r,x));
}
```

Queries must lie within the declared domain, and valid evaluations must remain below the chosen infinity sentinel.

Insertion and query take O(log V) over an integer domain of width V.

The tree does not explicitly maintain the entire geometric envelope.

It maintains sufficient local information to determine the best line at a requested coordinate.

The geometry has been subjected to territorial administration.

## XXIII. Convex Hull Trick: The DP Has Become a Geometry Problem

Consider a recurrence:

$$
\mathrm{dp}[i] = \min_j \bigl(\mathrm{dp}[j] + b[j]\,a[i]\bigr)
$$

For each j, define a line:

`y = b[j]*x + dp[j]`

Then computing `dp[i]` becomes a minimum-line query at `x=a[i]`.

The dynamic programming recurrence has become a geometric lower envelope.

### Monotone hull

For minimum queries with strictly decreasing slopes and nondecreasing query coordinates:

```cpp
deque<Line> h;

bool bad(Line a,Line b,Line c) {
    return ((__int128)b.b-a.b)*
           ((__int128)b.m-c.m)
        >= ((__int128)c.b-b.b)*
           ((__int128)a.m-b.m);
}

void add(Line x) {
    while (h.size()>=2 &&
           bad(h[h.size()-2],h.back(),x))
        h.pop_back();

    h.push_back(x);
}

__int128 query(ll x) {
    while (h.size()>=2 &&
           h[0].eval(x)>=h[1].eval(x))
        h.pop_front();

    return h.front().eval(x);
}
```

Requires a nonempty hull, the stated monotonicity, distinct slopes, and representable cross-product arithmetic.

Handle equal slopes separately by retaining the smaller intercept.

Under these assumptions, operations take amortized O(1).

### The alternatives

| Situation | Suitable approach |
|---|---|
| Monotone slopes and queries | Deque hull |
| Monotone slopes, arbitrary queries | Hull with binary search |
| Arbitrary insertion order | Dynamic line container or Li Chao tree |
| Known discrete query coordinates | Coordinate-compressed Li Chao tree |
| Segment-restricted lines | Li Chao tree with interval insertion |

The programmer has discovered a quadratic recurrence.

The editorial has discovered geometry.

The programmer is experiencing the consequences.

## XXIV. Tries: Identity Through Prefix Investigation

A trie organizes strings according to their prefixes.

Each transition consumes a symbol.

Common prefixes share structural representation.

| Structure | Description |
|---|---|
| Ordinary trie | Your identity has been investigated one character at a time. |
| Binary trie | Your identity has been investigated one bit at a time. |
| Radix tree | Several consecutive administrative transitions have been consolidated. |
| Patricia trie | The organization has eliminated unnecessary branching paperwork. |
| Ternary search trie | Character transitions have acquired comparison-based alternatives. |
| Aho–Corasick automaton | The trie has learned where to continue after disappointment. |

### Binary XOR trie

```cpp
struct Trie {
    vector<array<int,2>> t={{-1,-1}};

    void add(ull x) {
        int p=0;

        for (int b=63;b>=0;--b) {
            int k=x>>b&1;

            if (t[p][k]==-1) {
                t[p][k]=t.size();
                t.push_back({-1,-1});
            }

            p=t[p][k];
        }
    }

    ull maxxor(ull x) {
        int p=0;
        ull ans=0;

        for (int b=63;b>=0;--b) {
            int k=x>>b&1;

            if (t[p][k^1]!=-1) {
                ans|=1ULL<<b;
                k^=1;
            }

            p=t[p][k];
        }

        return ans;
    }
};
```

Requires at least one inserted value before querying.

Assumes 64-bit unsigned integers.

The trie chooses the opposite bit whenever possible, beginning with the most significant bit.

Greedy has acquired a physical organizational structure.

### Trie memory consumption

An alphabet of size 26 and one million nodes requires approximately 104 MB for dense 32-bit transition arrays alone.

The strings were relatively small.

Their organizational paperwork was not.

## XXV. Suffix Structures: Text with Excessive Historical Documentation

| Structure | Description |
|---|---|
| Suffix array | Every suffix has received a lexicographic rank. |
| LCP array | Adjacent suffixes have documented their shared history. |
| Suffix tree | All suffixes have been compressed into a branching institution. |
| Suffix automaton | Substrings with equivalent ending-position behavior have been grouped. |
| Eertree | Palindromes have established an independent administrative graph. |
| FM-index | Your text has been compressed without surrendering all search capabilities. |
| Burrows–Wheeler transform | Text has been rearranged to make its redundancies more administratively convenient. |

### Suffix automaton extension

```cpp
struct State {
    int len=0,link=-1;
    map<char,int> go;
};

vector<State> st(1);
int last=0;

void extend(char c) {
    int cur=st.size();
    st.push_back(State{});
    st[cur].len=st[last].len+1;

    int p=last;

    while (p!=-1 && !st[p].go.count(c)) {
        st[p].go[c]=cur;
        p=st[p].link;
    }

    if (p==-1) {
        st[cur].link=0;
    } else {
        int q=st[p].go[c];

        if (st[p].len+1==st[q].len) {
            st[cur].link=q;
        } else {
            int cl=st.size();
            st.push_back(st[q]);
            st[cl].len=st[p].len+1;

            while (p!=-1 &&
                   st[p].go.count(c) &&
                   st[p].go[c]==q) {
                st[p].go[c]=cl;
                p=st[p].link;
            }

            st[q].link=st[cur].link=cl;
        }
    }

    last=cur;
}
```

Call `extend` for each character of the input.

For a nonempty string of length n, the automaton has O(n) states, at most `2n−1` when n is at least two.

### Counting distinct substrings

```cpp
ll ans=0;

for (int i=1;i<(int)st.size();++i)
    ans+=st[i].len-st[st[i].link].len;
```

Each state represents an interval of substring lengths sharing the relevant ending-position behavior.

The total number of distinct substrings follows from summing those interval sizes.

The quadratic collection of substrings has been compressed into linear structural information.

The string has become an equivalence relation.

## XXVI. Heavy-Light Decomposition: Trees with Preferred Career Paths

Heavy-light decomposition partitions a rooted tree into chains.

Each vertex selects a child with maximum subtree size as its heavy child.

All remaining child edges are light.

Every root-to-vertex path crosses O(log n) light edges.

### Preprocessing

```cpp
void dfs(int u,int p) {
    par[u]=p;
    sz[u]=1;
    heavy[u]=-1;

    for (int v:g[u]) {
        if (v==p) continue;

        dep[v]=dep[u]+1;
        dfs(v,u);
        sz[u]+=sz[v];

        if (heavy[u]==-1 ||
            sz[v]>sz[heavy[u]])
            heavy[u]=v;
    }
}

void decomp(int u,int h) {
    head[u]=h;
    pos[u]=timer++;

    if (heavy[u]!=-1)
        decomp(heavy[u],h);

    for (int v:g[u])
        if (v!=par[u] && v!=heavy[u])
            decomp(v,v);
}
```

Initialize the timer to zero, the root depth appropriately, and call `dfs(root,-1)` followed by `decomp(root,root)`.

### Path sum

```cpp
ll path(int u,int v) {
    ll ans=0;

    while (head[u]!=head[v]) {
        if (dep[head[u]]<dep[head[v]])
            swap(u,v);

        ans+=seg.query(pos[head[u]],pos[u]+1);
        u=par[head[u]];
    }

    if (dep[u]>dep[v]) swap(u,v);

    return ans+seg.query(pos[u],pos[v]+1);
}
```

Assumes a segment tree storing vertex values in decomposition order.

The path is divided into O(log n) contiguous intervals.

Each interval query takes O(log n).

The tree query takes O(log² n).

For noncommutative aggregates, preserve traversal direction and the order of the pieces.

### The HLD experience

The problem contains a tree.

The tree has been flattened.

The path has become several array intervals.

The array intervals have been delegated to a segment tree.

The segment tree has been given lazy propagation.

The original tree has been subjected to considerable administrative transformation.

The answer is still a sum.

## XXVII. Splay Trees: Frequently Visited Employees Get Promoted

A splay tree moves an accessed node toward the root through rotations.

It does not maintain an explicit AVL-style height invariant or red-black color invariant.

Instead, its amortized analysis establishes logarithmic operation costs over sequences of operations.

| Rotation | Description |
|---|---|
| Zig | The employee's manager is already the root. Promote once. |
| Zig-zig | Employee and manager occupy corresponding sides of the hierarchy. Restructure twice. |
| Zig-zag | Employee and manager occupy opposing sides. Restructure accordingly. |

### The central idea

Frequently accessed elements tend to remain near the root.

A particular operation may take linear time.

The sequence receives an amortized logarithmic guarantee.

The tree's physical organization adapts to its workload.

Management has implemented an access-frequency-sensitive promotion policy.

### Why competitive programmers care

Splay trees support split and join operations and form the basis of common link-cut tree implementations.

The ordinary splay tree reorganizes one search tree.

The link-cut tree reorganizes representations of paths inside a dynamic forest.

The organizational restructuring has acquired another level of abstraction.

## XXVIII. Link-Cut Trees: The Forest Has Acquired Dynamic Management

A link-cut tree maintains a forest under operations such as linking two trees, cutting an edge, and querying information along paths.

A common implementation represents preferred paths using auxiliary splay trees.

The represented forest and the auxiliary trees are different organizational structures.

This is an important distinction.

It is also the source of considerable suffering.

| Operation | Description |
|---|---|
| `access(x)` | Rearrange preferred paths so the represented root-to-x path becomes accessible. |
| `makeroot(x)` | The organization has appointed a new root. |
| `findroot(x)` | Identify the current ultimate administrative superior. |
| `link(x,y)` | Establish a relationship between separate organizations. |
| `cut(x,y)` | Dissolve an existing direct relationship. |
| `split(x,y)` | Expose the represented path between two employees. |
| Auxiliary root | A root in the splay representation, not necessarily the represented forest. |
| Preferred edge | A relationship currently selected for special representation. |
| Virtual child | A represented-tree child outside the current preferred path. |

### Core representation

Use vertex indices beginning at one, with zero representing the null node.

```cpp
struct N {
    int ch[2]={};
    int p=0;
    bool rev=false;
    ll val=0,sum=0;
};

vector<N> t;
```

Initialize `t` with n+1 nodes, including the all-zero sentinel.

### Auxiliary root detection

```cpp
bool isroot(int x) {
    int p=t[x].p;

    return !p ||
        (t[p].ch[0]!=x && t[p].ch[1]!=x);
}
```

The parent pointer can represent an auxiliary-tree parent or a path-parent relationship.

The same field has acquired two related administrative responsibilities.

### Aggregate and reversal

```cpp
void pull(int x) {
    t[x].sum=t[x].val
        +t[t[x].ch[0]].sum
        +t[t[x].ch[1]].sum;
}

void flip(int x) {
    if (!x) return;

    swap(t[x].ch[0],t[x].ch[1]);
    t[x].rev^=1;
}

void push(int x) {
    if (!t[x].rev) return;

    flip(t[x].ch[0]);
    flip(t[x].ch[1]);
    t[x].rev=false;
}
```

### Rotation

```cpp
void rotate(int x) {
    int y=t[x].p,z=t[y].p;
    int k=t[y].ch[1]==x;
    int w=t[x].ch[k^1];

    if (!isroot(y))
        t[z].ch[t[z].ch[1]==y]=x;

    t[x].p=z;
    t[x].ch[k^1]=y;
    t[y].p=x;

    t[y].ch[k]=w;
    if (w) t[w].p=y;

    pull(y);
    pull(x);
}
```

### Splaying

```cpp
void splay(int x) {
    vector<int> st={x};

    for (int y=x;!isroot(y);)
        st.push_back(y=t[y].p);

    while (!st.empty()) {
        push(st.back());
        st.pop_back();
    }

    while (!isroot(x)) {
        int y=t[x].p,z=t[y].p;

        if (!isroot(y)) {
            bool a=t[y].ch[1]==x;
            bool b=t[z].ch[1]==y;

            rotate(a==b?y:x);
        }

        rotate(x);
    }
}
```

Propagate reversal flags before rotations.

Otherwise, the physical child arrangement may not correspond to the logical orientation assumed by the rotation.

The data structure has become incorrect in two different coordinate systems.

### Access

```cpp
void access(int x) {
    int last=0;

    for (int y=x;y;y=t[y].p) {
        splay(y);
        t[y].ch[1]=last;

        if (last) t[last].p=y;

        pull(y);
        last=y;
    }

    splay(x);
}
```

The detached former right child's parent pointer intentionally remains a path-parent relationship.

This is not an ordinary binary search tree.

### Rerooting and connectivity

```cpp
void makeroot(int x) {
    access(x);
    flip(x);
}

int findroot(int x) {
    access(x);
    push(x);

    while (t[x].ch[0]) {
        x=t[x].ch[0];
        push(x);
    }

    splay(x);
    return x;
}
```

### Linking and cutting

```cpp
bool link(int x,int y) {
    makeroot(x);

    if (findroot(y)==x)
        return false;

    t[x].p=y;
    return true;
}

bool cut(int x,int y) {
    makeroot(x);
    access(y);

    if (t[y].ch[0]!=x || t[x].ch[1])
        return false;

    t[y].ch[0]=0;
    t[x].p=0;
    pull(y);

    return true;
}
```

### Path aggregate

```cpp
ll pathsum(int x,int y) {
    makeroot(x);
    access(y);
    return t[y].sum;
}
```

Requires x and y to be connected.

For point assignment:

```cpp
void setval(int x,ll v) {
    access(x);
    t[x].val=v;
    pull(x);
}
```

These operations have amortized O(log n) complexity under the standard link-cut tree analysis.

This compact implementation maintains vertex path sums, not arbitrary represented-subtree aggregates.

### The link-cut tree experience

The programmer has implemented a dynamic forest.

The forest contains trees.

The trees are represented through paths.

The paths are represented through splay trees.

The splay trees change shape during queries.

The parent pointer does not always represent the same kind of parent.

The root is not necessarily the root.

The child is not necessarily the child.

The query modifies the data structure.

The result is a number.

The number is incorrect.

The programmer has no idea which tree to inspect.

## XXIX. Euler Tour Trees and Top Trees: Alternative Forest Bureaucracies

| Structure | Description |
|---|---|
| Euler tour tree | Represent a dynamic tree through a dynamically maintained traversal sequence. |
| Link-cut tree | Represent preferred paths through auxiliary search trees. |
| Top tree | Represent a dynamic tree through hierarchically combined clusters with small boundaries. |
| Dynamic connectivity structure | Maintain connectivity despite the general graph's unwillingness to remain a forest. |

Euler tour trees are particularly natural for certain component and rooted-subtree aggregate problems.

Link-cut trees are particularly natural for path aggregates.

Top trees provide a powerful cluster-based abstraction for sophisticated dynamic tree information.

None is a universal replacement for the others.

The programmer has read the words "dynamic tree."

The programmer has selected a link-cut tree before reading the actual operations.

This is an architectural decision with consequences.

## XXX. B-Trees: Storage Has Become Expensive to Visit

Ordinary binary search trees minimize the number of comparisons through logarithmic depth.

For databases and storage systems, the cost of retrieving a node can dominate the cost of comparisons inside it.

B-trees address this through high branching factors and nodes containing many keys.

| Concept | Description |
|---|---|
| Fanout | Management has acquired many direct reports. |
| Page | A physically meaningful unit of accommodation. |
| Node split | The department has exceeded its occupancy allowance. |
| Node merge | Two insufficiently populated departments have been consolidated. |
| Redistribution | Neighboring departments have exchanged employees. |
| B+ tree leaf | Actual records have been concentrated at the bottom of the hierarchy. |
| Leaf links | Adjacent leaf pages have established direct communication. |
| Range scan | Begin at the appropriate location and visit neighboring records. |

A B-tree with a branching factor of hundreds can represent enormous collections with very few levels.

The CPU performs several additional comparisons.

The storage system avoids additional expensive visits.

This is an excellent trade.

### The cache-aware perspective

B-trees are not exclusively useful on disks.

Similar high-fanout arrangements can improve in-memory locality by reducing pointer chasing and organizing more useful information into nearby memory.

The processor has been requesting this consideration since the linked list section.

## XXXI. LSM Trees: Write Now, Organize Later

A log-structured merge tree buffers writes and periodically merges sorted collections.

It is particularly useful for workloads requiring high write throughput.

| Concept | Description |
|---|---|
| Memtable | Recent changes have been retained in memory. |
| Write-ahead log | Recent changes have acquired durability paperwork. |
| SSTable | A sorted collection has been granted immutable storage. |
| Flush | Memory-resident records have been transferred to persistent accommodation. |
| Compaction | Several historical collections have been consolidated. |
| Tombstone | A deleted record remains administratively visible until appropriate cleanup. |
| Bloom filter | This collection probably does not require investigation. |
| Write amplification | One logical write has generated several physical writes. |
| Read amplification | One logical lookup has required several physical investigations. |
| Space amplification | The stored representation has exceeded the logical population. |

The B-tree maintains an organized hierarchy during modifications.

The LSM tree accepts changes rapidly and schedules substantial reorganization afterward.

The data structure has formalized procrastination.

The background compaction process would like additional I/O bandwidth.

## XXXII. Probabilistic Data Structures: We Have an Estimate

Not every application requires exact information.

Approximate data structures can exchange a controlled degree of uncertainty for substantially reduced memory usage or computational cost.

| Structure | Description |
|---|---|
| Bloom filter | Probably present. Definitely absent. |
| Counting Bloom filter | Approximate membership with additional deletion paperwork. |
| Cuckoo filter | Approximate membership through compact fingerprints and relocation. |
| Quotient filter | Hash information has been divided into compact organizational components. |
| Count-Min Sketch | We have an approximate count, usually with an upward bias. |
| Count Sketch | Frequency estimation has acquired signed contributions. |
| HyperLogLog | Attendance has been estimated through unusual hash patterns. |
| MinHash | Set similarity has been approximated through representative hash values. |
| SimHash | Similar objects have been assigned approximately similar fingerprints. |
| KLL sketch | Quantiles have been estimated through compacted statistical records. |
| t-digest | Quantile estimation has developed particular interest in distribution tails. |

### Bloom filter

A Bloom filter uses a bit array and several hash-derived positions.

Insertion sets the relevant bits.

A membership query checks whether all relevant bits are set.

If any required bit is zero, the element is absent.

If all are one, the element may be present.

### Compact illustration

```cpp
struct Bloom {
    static constexpr int M=1<<20;
    bitset<M> b;

    void add(ull x) {
        ull h1=chash::mix(x);
        ull h2=chash::mix(x^0x9e3779b97f4a7c15ULL)|1;

        for (int i=0;i<7;++i)
            b[(h1+i*h2)&(M-1)]=1;
    }

    bool contains(ull x) {
        ull h1=chash::mix(x);
        ull h2=chash::mix(x^0x9e3779b97f4a7c15ULL)|1;

        for (int i=0;i<7;++i)
            if (!b[(h1+i*h2)&(M-1)])
                return false;

        return true;
    }
};
```

Uses the earlier mixing function and double-hashing-style position generation.

This is an illustrative implementation, not a security-oriented membership mechanism.

With m bits, n inserted elements, and k suitable hash positions, the approximate false-positive probability is:

$$
p \approx \left(1-e^{-kn/m}\right)^k
$$

The ordinary insertion-only Bloom filter has no false negatives.

It does have occasional false positives.

The data structure is confidently capable of saying no.

Its yes requires further investigation.

## XXXIII. Succinct Data Structures: The Paperwork Has Been Compressed

A succinct data structure aims to use space close to the information-theoretic minimum while supporting useful operations.

This is not merely ordinary compression.

The compressed representation must remain computationally useful.

| Concept | Description |
|---|---|
| Bitvector | Boolean information has been granted one bit per position. |
| Rank | Count set bits preceding a position. |
| Select | Locate the kth set bit. |
| Succinct tree | Tree topology has been compressed while retaining navigational capabilities. |
| Balanced parentheses | A rooted ordered tree has become punctuation. |
| LOUDS | Tree structure has been represented through level-order unary degree information. |
| Elias–Fano | Monotone integers have acquired a compact searchable representation. |
| RRR | Bitvectors have been compressed according to their combinatorial possibilities. |
| Compressed suffix array | Text indexing has been placed under strict space regulations. |

### Rank over packed bits

```cpp
vector<ull> w;
vector<int> pref;

int rank1(int i) {
    int q=i>>6,r=i&63;

    int ans=pref[q];

    if (r)
        ans+=__builtin_popcountll(
            w[q]&((1ULL<<r)-1));

    return ans;
}
```

Initialize `pref[q]` to the total number of set bits in words preceding q.

The function counts ones in `[0,i)`.

Allocate the prefix array with an extra terminal entry and ensure valid query bounds.

This simple implementation uses more auxiliary space than sophisticated succinct rank structures, but illustrates the central operation.

The Boolean array has been compressed.

The processor has been asked to count the remaining information directly.

## XXXIV. Bitsets: The Machine Word Has Become a Committee

A bitset stores Boolean values compactly and supports bitwise operations over groups of positions.

This can accelerate algorithms that would otherwise process individual Boolean states.

### Subset sum

```cpp
bitset<MAX_SUM+1> dp;
dp[0]=1;

for (int x:a)
    dp|=dp<<x;
```

Every possible sum is represented by a bit.

The transition is performed through shifts and bitwise OR.

A large collection of individual Boolean operations has been consolidated into machine-word operations.

### Graph intersections

```cpp
vector<bitset<MAXN>> g(n);

int common(int u,int v) {
    return (g[u]&g[v]).count();
}
```

This counts common neighbors.

For dense graphs, bitset-based operations can be remarkably effective.

The adjacency matrix has been compressed into a form the hardware finds agreeable.

### The complexity distinction

An algorithm performing O(n²) individual Boolean operations may be implemented using approximately O(n²/w) word operations, where w is the machine-word width.

The word-RAM model has entered the conversation.

The CPU would like recognition for its contribution.

## XXXV. Memory Pools: The Allocator Has Been Dismissed

Pointer-based data structures often create many small nodes.

Individual heap allocations introduce allocator overhead, metadata, and potentially poor locality.

Competitive programmers frequently replace general-purpose allocation with a preallocated node pool.

### Index-based pool

```cpp
struct Node {
    int l=0,r=0;
    ll val=0;
};

vector<Node> pool(1);

int make_node() {
    pool.push_back(Node{});
    return pool.size()-1;
}
```

Node zero serves as a sentinel.

Integer indices remain valid when the vector reallocates.

Pointers and references into the vector may not.

### The persistent-tree trap

```cpp
Node& x=pool[p];
pool.push_back(Node{});

// x may now be invalid.
```

The programmer chose integer indices to avoid pointer invalidation.

The programmer then retained a reference across allocation.

The allocator has returned to the discussion.

### Fixed-capacity pool

```cpp
Node pool[MAX_NODES];
int ptr=1;

int make_node() {
    assert(ptr<MAX_NODES);
    return ptr++;
}
```

This exchanges dynamic growth for a fixed resource budget.

Estimate the maximum number of nodes carefully.

The data structure has achieved efficient allocation.

It has also acquired the ability to exceed a statically declared accommodation limit.

## XXXVI. The Algebra of Range Queries

A substantial collection of data structures can be understood through the algebraic properties of their operations.

| Property | Meaning |
|---|---|
| Associativity | Parenthesization does not change the result. |
| Commutativity | Order does not change the result. |
| Identity | An element leaves other elements unchanged under the operation. |
| Inverse | An element can be algebraically undone. |
| Idempotence | Combining an element with itself changes nothing. |
| Distributivity | One operation interacts with another through a particular algebraic law. |
| Monoid | An associative operation with an identity. |
| Group | A monoid in which every element has an inverse. |
| Abelian group | A group whose operation is also commutative. |
| Monoid action | Updates act compatibly on another algebraic structure. |

### The range-query implications

Prefix sums exploit inverses.

A standard Fenwick sum tree exploits additive structure.

A generic segment tree exploits associativity and an identity.

An overlapping sparse table exploits idempotence in addition to associativity.

A disjoint sparse table requires associativity for nonempty queries.

A generic lazy segment tree requires compatible update composition and aggregate transformations.

Segment tree beats exploits additional properties of the actual stored values.

The data structures have been unified through abstract algebra.

The competitive programmer has learned why several superficially similar templates are not interchangeable.

## XXXVII. Data Structure Selection: An Administrative Decision Matrix

| Problem | Recurring suspicion |
|---|---|
| Static range sum | Prefix sums |
| Static range minimum | Sparse table |
| Static associative range aggregate | Disjoint sparse table |
| Point addition, range sum | Fenwick tree |
| Point assignment, general range aggregate | Segment tree |
| Compatible range updates and queries | Lazy segment tree |
| Range chmin/chmax with sums | Segment tree beats |
| Static range kth | Wavelet matrix or persistent segment tree |
| Historical point updates and queries | Persistent segment tree |
| Ordered dynamic set with ranks | Treap or order-statistics tree |
| Dynamic sequence reversal and insertion | Implicit treap |
| Insertion-only connectivity | DSU |
| Offline connectivity with deletions | Rollback DSU and segment tree over time |
| Static tree path queries with updates | Heavy-light decomposition |
| Dynamic forest path queries | Link-cut tree |
| Dynamic forest component information | Euler tour tree |
| Dynamic line insertion and point minimum | Li Chao tree |
| Monotone line insertion and queries | Deque convex hull |
| Prefix search | Trie |
| Approximate membership | Bloom filter |
| Approximate distinct count | HyperLogLog |

### The dangerous question

Which data structure is best?

For which operations?

With which constraints?

With which memory budget?

Under which computational model?

Online or offline?

Static or dynamic?

Exact or approximate?

The question has acquired prerequisites.

## XXXVIII. Practical Complexity: The Processor Has Opinions

| Implementation property | Description |
|---|---|
| Cache locality | Related records should live near one another. |
| Pointer chasing | The next memory address cannot be determined until the previous access completes. |
| Branch prediction | The processor has developed statistical expectations about your control flow. |
| Allocation overhead | Creating organizational records has its own cost. |
| False sharing | Independent threads have acquired conflicting responsibilities within one cache line. |
| Alignment | Memory objects have been placed according to hardware accommodation requirements. |
| Padding | The compiler has reserved additional space between fields. |
| Memory bandwidth | The rate of physical data movement is limiting the computation. |
| TLB pressure | Virtual address translation has exceeded its comfortable working set. |
| SIMD | Several operations have been consolidated into one instruction-level arrangement. |

### The node-size incident

```cpp
struct Node {
    bool flag;
    ll value;
    int child;
};
```

The programmer calculates:

1 + 8 + 4 = 13 bytes.

The ABI introduces alignment and padding.

On a typical 64-bit arrangement, the structure may occupy 24 bytes.

```cpp
struct Node {
    ll value;
    int child;
    bool flag;
};
```

A reordered arrangement may occupy 16 bytes.

The abstract data structure is unchanged.

The physical memory requirements have decreased substantially.

The [compiler installment](compilers-but-judgmental.html) would like credit.

## XXXIX. Data Structure Failure Modes

| Failure | Description |
|---|---|
| Invalid iterator | Your directions describe a previous organizational arrangement. |
| Dangling pointer | The resident has left, but their address remains in circulation. |
| Incorrect identity element | The supposedly neutral participant has influenced the result. |
| Nonassociative combine | The answer depends on how management divides the work. |
| Incorrect tag composition | Administrative instructions have been applied in the wrong historical order. |
| Missing push | Subordinates have not received their outstanding instructions. |
| Missing pull | Management's statistics are outdated. |
| Invalid treap merge | The two populations do not satisfy the required ordering arrangement. |
| Incorrect subtree size | Rank calculations have become geographically inaccurate. |
| Forgotten sentinel | A nonexistent employee has acquired computational responsibilities. |
| Path compression in rollback DSU | Historical modifications were made without retaining sufficient paperwork. |
| Invalid PBDS comparator | The organization has adopted an inconsistent ordering constitution. |
| Incorrect persistent update | A historical universe has been modified accidentally. |
| Memory pool overflow | The institution has exceeded its declared capacity. |
| Incorrect LCT root test | The auxiliary hierarchy has been mistaken for the represented hierarchy. |
| Incorrect lazy reversal | The organizational orientation is historically inaccurate. |
| Invalid beats condition | The update has been applied to a population whose distribution was insufficiently understood. |
| Overflow in line evaluation | Geometry has exceeded its numerical accommodation. |

### Debugging by invariants

A sophisticated data structure maintains several relationships that must remain true after every operation.

When debugging, explicitly check those relationships on small instances.

For example:

- Treap subtree sizes.
- Heap ordering.
- BST ordering.
- Segment tree aggregate consistency.
- DSU component sizes.
- Persistent version independence.
- Link-cut auxiliary parent-child relationships.

Compare against a simple brute-force implementation.

The advanced data structure exists to avoid doing unnecessary work on large inputs.

During testing, unnecessary work is frequently useful.

## XL. The Fundamental Laws of Data Structures

**First law:** A data structure is an agreement between its supported operations and its maintained invariants.

**Second law:** No data structure is universally optimal.

**Third law:** The array is more powerful than its implementation suggests.

**Fourth law:** The linked list is frequently less practical than its complexity table suggests.

**Fifth law:** Expected constant time is not unconditional constant time.

**Sixth law:** Amortized constant time does not guarantee that the next operation will be cheap.

**Seventh law:** A pointer remembers an address, not a lifetime.

**Eighth law:** Every sufficiently ambitious tree eventually acquires subtree statistics.

**Ninth law:** Every sufficiently ambitious segment tree eventually acquires lazy propagation.

**Tenth law:** Every sufficiently ambitious lazy propagation implementation eventually develops a bug involving composition order.

**Eleventh law:** Associativity is not commutativity.

**Twelfth law:** Idempotence is not invertibility.

**Thirteenth law:** A range update is not automatically compatible with a range aggregate.

**Fourteenth law:** The correct identity element is part of the algorithm.

**Fifteenth law:** Every sufficiently sophisticated persistent data structure eventually becomes a memory-budget problem.

**Sixteenth law:** The fastest allocation is frequently the allocation that was already performed.

**Seventeenth law:** Coordinate compression preserves order, not arithmetic distance.

**Eighteenth law:** Every sufficiently difficult static range-query problem eventually attracts a wavelet tree.

**Nineteenth law:** Every sufficiently structured quadratic recurrence eventually attracts a line container.

**Twentieth law:** Every sufficiently difficult offline connectivity problem eventually attracts a segment tree over time.

**Twenty-first law:** Rollback requires remembering what changed.

**Twenty-second law:** Persistence requires preserving what did not change.

**Twenty-third law:** Lazy propagation requires remembering what has not yet changed locally.

**Twenty-fourth law:** These are three different interpretations of historical information.

**Twenty-fifth law:** Every sufficiently advanced dynamic tree contains another interpretation of the word "tree."

**Twenty-sixth law:** The root of an auxiliary tree is not necessarily the root of anything the user originally requested.

**Twenty-seventh law:** A probabilistic data structure must be understood through its error guarantees.

**Twenty-eighth law:** The processor does not execute asymptotic notation.

**Twenty-ninth law:** The allocator is part of the performance model.

**Thirtieth law:** A data structure with a smaller theoretical operation count may perform more physical memory accesses.

**Thirty-first law:** A successful sample test establishes that the sample test succeeded.

**Thirty-second law:** A correct invariant with an incorrect implementation remains an incorrect program.

**Thirty-third law:** The most sophisticated available data structure is not necessarily the intended data structure.

**Thirty-fourth law:** Sometimes the intended solution is a Fenwick tree.

**Thirty-fifth law:** Sometimes the intended solution is a prefix sum.

**Thirty-sixth law:** Sometimes the intended solution is literally an array.

---

Humanity has developed data structures capable of maintaining alternate historical versions of information, reorganizing dynamic forests, answering statistical queries over compressed representations, and supporting operations whose complexity involves the inverse Ackermann function.

We have balanced search trees, probabilistic membership structures, succinct indexes, amortized organizational hierarchies, persistent memory arrangements, and sophisticated algebraic abstractions.

We have segment trees that inspect their own value distributions.

We have trees that represent other trees.

We have trees that represent paths inside trees using trees that reorganize themselves during queries.

And yet, somewhere, a competitive programmer is staring at a terminal.

They have implemented a persistent implicit treap.

It supports insertion, deletion, reversal, range aggregation, and historical versions.

The implementation uses a custom allocator.

The priorities are randomized.

The lazy tags compose correctly.

The memory usage is acceptable.

The solution has passed the stress tester.

The submission receives:

```text
Wrong Answer
```

The programmer investigates the persistent representation.

They investigate the lazy propagation.

They investigate the random priorities.

They investigate the split and merge operations.

They investigate the allocator.

They reread the statement.

The input is one-indexed.

*Structure. Maintained.*

*Invariant. Preserved.*

*Index. Incorrect.*
