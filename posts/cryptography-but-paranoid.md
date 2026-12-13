---
title: Cryptography, but Paranoid
date: 2026-12-10
description: An unnecessarily disrespectful investigation into the mathematics of mutual distrust.
tags: cryptography, security, humor
series: computing-but-disrespectful
---

*An unnecessarily disrespectful investigation into the mathematics of mutual distrust.*

Cryptography is the science of protecting information in the presence of adversaries.

Alice wants to communicate with Bob.

Eve wants to listen.

Mallory wants to interfere.

Trent is allegedly trustworthy.

Oscar has been introduced because the previous four individuals were insufficient to describe the threat model.

Nobody knows why Alice and Bob continue communicating over this particular channel.

The mathematics department has received funding.

## I. The Major Cryptographic Institutions

| Primitive | Description |
|---|---|
| Symmetric encryption | We both know something that everyone else must not know. |
| Asymmetric encryption | You may send me secrets without knowing my secrets. |
| Hash function | Your information has acquired a practically irreversible fingerprint. |
| MAC | Your fingerprint has acquired authorization requirements. |
| Digital signature | I can prove that I approved this particular collection of bytes. |
| Key exchange | We establish a secret while discussing the matter publicly. |
| KDF | One secret has acquired several specialized descendants. |
| Password hashing | Guessing has been placed under computational budget constraints. |
| AEAD | Your message is private, and unauthorized modifications are detectable. |
| Commitment scheme | I have made a decision. You may verify it later. |
| Zero-knowledge proof | I know something. You will become convinced without learning what it is. |
| Secret sharing | Nobody has been trusted with the entire secret. |
| Homomorphic encryption | Perform arithmetic on information you are not authorized to understand. |
| Multiparty computation | Several mutually suspicious individuals would like to calculate something together. |
| Oblivious transfer | I will give you something without knowing which thing you received. |
| Post-quantum cryptography | The mathematics department has been informed about a potential future computer. |

Cryptography is not a single solution.

It is a collection of extremely specialized solutions to extremely specific manifestations of distrust.

## II. Classical Cryptography: Security Through Historical Optimism

| Cipher | Description |
|---|---|
| Caesar | Your security parameter is approximately the alphabet. |
| ROT13 | Encryption for individuals who would prefer not to manage keys. |
| Atbash | The alphabet has been instructed to face the opposite direction. |
| Affine cipher | Caesar has discovered multiplication. |
| Substitution cipher | Every letter has received an alternate identity. |
| Vigenère | Caesar has acquired a scheduling system. |
| Beaufort | Vigenère has developed subtraction-related opinions. |
| Playfair | Letters have been placed into administrative partnerships. |
| Hill cipher | Linear algebra has been granted security responsibilities. |
| Rail fence | Your message has been arranged into decorative railway infrastructure. |
| Columnar transposition | The letters are unchanged. Their seating arrangement is confidential. |
| Enigma | Substitution has acquired mechanical infrastructure. |
| One-time pad | Mathematically excellent. Logistically inconvenient. |

### Caesar cipher

The encryption function:

$$
E(x) = (x+k)\bmod 26
$$

The decryption function:

$$
D(x) = (x-k)\bmod 26
$$

The security parameter is k.

There are 26 possibilities.

One of them is doing nothing.

The cryptographic infrastructure has a rather limited computational horizon.

### The one-time pad

For a uniformly random, independent, secret key of the same length as the message:

$$
C = M \oplus K
$$

$$
M = C \oplus K
$$

Under the required assumptions, the ciphertext reveals no information about the plaintext.

Perfect secrecy.

Not computational secrecy.

Not secrecy until a sufficiently ambitious computer arrives.

Perfect secrecy.

Unfortunately, the key must be as long as the message, securely distributed, and never reused.

The mathematics department has solved the problem.

The logistics department has resigned.

## III. Number Theory: Integers Have Acquired Security Clearance

Modern cryptography relies heavily on mathematical structures whose operations exhibit useful computational asymmetries.

Some operations are easy.

Related inverse problems are believed to be difficult.

Entire industries have been constructed around this distinction.

| Concept | Description |
|---|---|
| Prime number | An integer that has declined further organizational decomposition. |
| Composite number | An integer with undisclosed corporate subsidiaries. |
| GCD | The largest shared mathematical affiliation. |
| Modular arithmetic | Integers have been placed inside a circular jurisdiction. |
| Modular inverse | Your multiplication has been administratively reversed. |
| Euler's totient | Count the integers with no nontrivial shared factors. |
| Fermat's little theorem | Prime numbers have predictable administrative behavior. |
| Euler's theorem | Fermat's observation has acquired broader jurisdiction. |
| Chinese remainder theorem | Several local numerical statements establish a global statement. |
| Quadratic residue | An integer has admitted to being somebody's square. |
| Legendre symbol | A compact statement concerning quadratic affiliation. |
| Jacobi symbol | The Legendre symbol has acquired composite organizational responsibilities. |
| Primitive root | One element can generate the entire relevant multiplicative group. |
| Discrete logarithm | Exponentiation has declined to provide convenient reverse directions. |

### Modular exponentiation

```cpp
ll modpow(ll a,ll e,ll m) {
    ll r=1%m;

    while (e) {
        if (e&1)
            r=(__int128)r*a%m;

        a=(__int128)a*a%m;
        e>>=1;
    }

    return r;
}
```

Assumes nonnegative a and e and positive m.

Exponentiation by squaring takes O(log e) modular multiplications.

The exponent may be enormous.

The number of required operations is comparatively modest.

The discrete logarithm problem asks for the exponent given the result and the appropriate group elements.

The mathematical convenience has become directionally asymmetric.

This is educational arithmetic code, not a constant-time cryptographic implementation.

### Extended Euclidean algorithm

```cpp
ll egcd(ll a,ll b,ll& x,ll& y) {
    if (!b) {
        x=1;
        y=0;
        return a;
    }

    ll u,v;
    ll g=egcd(b,a%b,u,v);

    x=v;
    y=u-(a/b)*v;

    return g;
}
```

For positive inputs and representable intermediate arithmetic, this computes coefficients satisfying:

$$
ax+by=\gcd(a,b)
$$

When the GCD is one, x provides a modular inverse of a modulo b.

Division has been reconstructed through integer negotiation.

## IV. Abstract Algebra: Distrust Has Been Formalized

| Structure | Description |
|---|---|
| Semigroup | Operations associate. Management can divide the work. |
| Monoid | The organization has acquired a neutral participant. |
| Group | Every operation has an appropriate reversal. |
| Abelian group | The participants have agreed that order does not matter. |
| Ring | Addition and multiplication have established a joint administration. |
| Field | Nonzero elements have acquired multiplicative inverses. |
| Finite field | The entire mathematical population is finite. |
| Extension field | The field has expanded its territory using polynomials. |
| Cyclic group | One individual can generate the entire population. |
| Subgroup | A smaller organization obeys the same internal rules. |
| Group order | Official population. |
| Element order | How long until repeated application returns to the beginning? |
| Homomorphism | Two mathematical organizations preserve compatible operations. |
| Isomorphism | The organizations are structurally equivalent despite different paperwork. |

### Finite fields

In GF(p), where p is prime, arithmetic is performed modulo p.

Every nonzero element has a multiplicative inverse.

In GF(2⁸), elements can be represented as binary polynomials reduced modulo an appropriate irreducible polynomial.

There are 256 elements.

This is not the same mathematical structure as integers modulo 256.

The notation looked similar.

The algebra did not consent to the equivalence.

AES uses GF(2⁸).

The byte has acquired a mathematical identity beyond its numerical value.

## V. Security Definitions: What Exactly Are We Worried About?

Saying that an encryption algorithm is secure is insufficient.

Secure against whom?

With access to what?

Under which computational assumptions?

With what probability of success?

The word "secure" has acquired several pages of prerequisites.

| Definition | Description |
|---|---|
| Information-theoretic security | Unlimited computation does not resolve the uncertainty. |
| Computational security | Resolution is believed to require infeasible computational resources. |
| Semantic security | The ciphertext should not reveal useful additional information about the message. |
| IND-CPA | Chosen plaintexts should not make challenge ciphertexts distinguishable. |
| IND-CCA | Even controlled access to decryption should not resolve the challenge. |
| EUF-CMA | Obtaining signatures on chosen messages should not enable a new valid forgery. |
| SUF-CMA | Even producing a different valid signature for an already signed message is restricted. |
| Forward secrecy | Future long-term key compromise should not expose appropriately protected past sessions. |
| Post-compromise security | A protocol can recover security after certain compromise conditions cease. |
| Non-malleability | Unauthorized transformations should not produce meaningfully related protected messages. |
| Authentication | Establish the relevant identity or message origin. |
| Integrity | Establish that the relevant information has not been altered improperly. |
| Confidentiality | Keep the information private. |

### The security game

A cryptographic security definition frequently describes an experiment involving an adversary and a challenger.

The adversary receives certain capabilities.

The challenger establishes a particular condition.

The adversary attempts to distinguish, predict, or construct something.

Security is defined by bounding the adversary's advantage.

The mathematics department has turned distrust into a competitive programming problem with probabilistic scoring.

### Negligible probability

A negligible function decreases faster than the reciprocal of every positive polynomial in the security parameter.

"Probably fine" is not a formal security definition.

The mathematics department would like a bound.

## VI. Symmetric Encryption: Shared Secrets, Shared Responsibilities

| Algorithm | Description |
|---|---|
| DES | Fifty-six bits of historical optimism. |
| Triple DES | DES has been asked to compensate for its age through repetition. |
| AES | Your bytes have been subjected to several rounds of administrative confusion. |
| Blowfish | The key schedule has considerable startup responsibilities. |
| Twofish | Blowfish's successor has entered the standards competition. |
| Serpent | Security margins have been given substantial consideration. |
| Camellia | AES has an internationally standardized colleague. |
| IDEA | Several algebraic operations have been instructed to cooperate. |
| RC4 | A historically popular stream cipher with historically unfortunate statistical behavior. |
| Salsa20 | Addition, rotation, XOR. |
| ChaCha20 | Addition, rotation, XOR, but with revised organizational choreography. |
| XChaCha20 | ChaCha20 has acquired considerably more nonce accommodation. |

### Block cipher versus stream cipher

A block cipher transforms fixed-size blocks under a key.

A stream cipher generates a pseudorandom keystream that is combined with the message.

A block cipher can be used in constructions that behave like stream encryption.

The distinction is architectural, not merely a question of whether the input arrives continuously.

### AES

AES operates on 128-bit blocks.

The standardized key lengths are 128, 192, and 256 bits.

The corresponding round counts are 10, 12, and 14.

| Operation | Description |
|---|---|
| SubBytes | Each byte has been assigned a nonlinear alternate identity. |
| ShiftRows | The employees have changed seating arrangements. |
| MixColumns | Entire departments have been subjected to finite-field mixing. |
| AddRoundKey | The secret key has intervened in the proceedings. |
| Key expansion | The original secret has generated round-specific paperwork. |

The final round omits MixColumns.

The administrative procedure has a slightly different closing ceremony.

AES is not simply a collection of arbitrary transformations.

Its components are designed to provide nonlinear substitution and diffusion with carefully analyzed security properties.

### ChaCha20

ChaCha20 uses addition modulo 2³², bitwise rotation, and XOR.

This family of operations is commonly abbreviated ARX.

The algorithm does not require a large substitution table.

It is particularly attractive for efficient software implementations.

AES has acquired dedicated hardware instructions on many processors.

ChaCha20 has acquired an enthusiastic software implementation community.

The benchmark depends on the processor.

## VII. Modes of Operation: The Block Cipher Was Not the Entire Solution

A block cipher transforms one fixed-size block.

The programmer would like to encrypt a document.

An additional construction is required.

| Mode | Description |
|---|---|
| ECB | Every identical block has received an identical encrypted identity. |
| CBC | Each block has acquired historical dependencies. |
| CFB | A block cipher has been recruited into stream-like responsibilities. |
| OFB | The cipher repeatedly generates material for a separate keystream. |
| CTR | A counter has been granted pseudorandom transformation responsibilities. |
| GCM | Counter-mode encryption has acquired authentication through finite-field arithmetic. |
| CCM | Counter mode and CBC-MAC have established a joint administration. |
| XTS | Storage sectors have acquired position-dependent encryption. |
| SIV | Nonce misuse resistance has received additional architectural consideration. |
| OCB | Encryption and authentication have negotiated an efficient combined arrangement. |

### ECB

Identical plaintext blocks encrypted under the same key produce identical ciphertext blocks.

The individual blocks may be cryptographically transformed.

The structural patterns remain visible.

The penguin is still recognizable.

The penguin has become the unofficial mascot of inappropriate mode selection.

### CBC

Cipher block chaining incorporates the previous ciphertext block into the encryption of the next block.

The first block uses an initialization vector.

CBC alone does not provide message authentication.

Its IV and padding requirements must be handled correctly.

The block cipher is secure.

The surrounding construction may still be inappropriate.

### CTR

Counter mode transforms successive counter values into keystream blocks.

Encryption and decryption combine that keystream with the corresponding message bytes.

Counter inputs must not repeat under the same key.

CTR is parallelizable and supports convenient random access.

CTR alone does not authenticate the message.

The programmer has achieved confidentiality.

Integrity has not been included in the purchase.

### GCM

Galois/Counter Mode combines counter-mode encryption with an authentication mechanism based on GHASH.

It provides authenticated encryption when used correctly.

Its nonce requirements are consequential.

The authentication tag must be verified before unauthenticated plaintext is trusted.

The programmer has selected a modern construction.

The construction still expects the programmer to read its documentation.

## VIII. Authenticated Encryption: Privacy Is Not Integrity

Encryption answers:

"Can unauthorized individuals read this?"

Authentication answers:

"Can unauthorized individuals modify this without detection?"

These are different questions.

| Construction | Description |
|---|---|
| Encrypt-only | Your message is confidential. Its integrity has not been established. |
| MAC-only | Your message is authenticated. Everyone may still be able to read it. |
| Encrypt-then-MAC | Encrypt the message, then authenticate the appropriate encrypted representation. |
| MAC-then-encrypt | Authentication has been placed inside the encryption arrangement. |
| Encrypt-and-MAC | Both operations occur, but the composition requires careful analysis. |
| AEAD | Confidentiality and authentication have been supplied through one defined interface. |
| Associated data | Information that remains visible but must not be modified undetectably. |
| Authentication tag | Cryptographic evidence of the message's integrity and authenticity under the key. |

### AEAD's interface

Conceptually:

`seal(key, nonce, plaintext, associated_data)`

returns a ciphertext and authentication tag.

`open(key, nonce, ciphertext, associated_data, tag)`

returns the authenticated plaintext or failure.

The associated data is authenticated but not encrypted.

The authentication tag is not an optional decorative checksum.

Failure means failure.

### Modern choices

| Construction | Description |
|---|---|
| AES-GCM | Excellent when the hardware and nonce management cooperate. |
| ChaCha20-Poly1305 | ARX encryption has established a partnership with polynomial authentication. |
| XChaCha20-Poly1305 | The nonce has acquired enough space to make random generation practical under appropriate limits. |
| AES-GCM-SIV | The architecture has acknowledged that nonce-management mistakes occur. |

The preferred construction depends on the protocol, library, interoperability requirements, and threat model.

The preferred implementation is generally not the one written during lunch.

## IX. Hash Functions: Irreversible Administrative Fingerprints

A cryptographic hash function maps arbitrary-length input to a fixed-length output.

It is not encryption.

There is no decryption key.

Information has been compressed into a digest, not placed into reversible confidential accommodation.

| Algorithm | Description |
|---|---|
| MD4 | Historical infrastructure. |
| MD5 | Your fingerprint has lost its collision-resistance credentials. |
| SHA-1 | The fingerprint has experienced a similar professional setback. |
| SHA-224 | SHA-2 with a shorter standardized digest. |
| SHA-256 | Your information has acquired a 256-bit fingerprint. |
| SHA-512 | The fingerprint has acquired additional accommodation. |
| SHA-3 | Hashing has become a sponge. |
| SHAKE128 | The sponge will produce as much output as requested. |
| SHAKE256 | The sponge has acquired a larger security target. |
| BLAKE2 | Cryptographic hashing with substantial performance ambitions. |
| BLAKE3 | Hashing has discovered parallel organizational infrastructure. |
| RIPEMD-160 | A historically important fingerprint with a comparatively small modern output size. |
| Whirlpool | Hashing has adopted block-cipher-inspired architecture. |

### The three major resistance properties

| Property | Question |
|---|---|
| Preimage resistance | Given a digest, can you find an input producing it? |
| Second-preimage resistance | Given an input, can you find another input producing the same digest? |
| Collision resistance | Can you find any two distinct inputs producing the same digest? |

These are related but distinct properties.

A collision does not automatically provide a practical preimage.

A hash function can lose collision resistance without every conceivable application failing identically.

The security assessment requires more than announcing that the algorithm has been broken.

### The birthday bound

For an ideal n-bit hash, generic collision search requires approximately $2^{n/2}$ evaluations for a substantial probability of success.

Generic preimage search requires approximately $2^n$ evaluations.

A 256-bit digest therefore provides approximately 128 bits of generic collision resistance.

The birthday paradox has acquired security-budget responsibilities.

### The hash function's internal architecture

| Construction | Description |
|---|---|
| Merkle–Damgård | Process blocks through a chained compression function. |
| Davies–Meyer | A block cipher has been recruited into compression responsibilities. |
| Sponge | Absorb information, permute internal state, squeeze output. |
| Tree hashing | Independent portions of the message have received parallel processing responsibilities. |
| XOF | The output length has become negotiable. |
| Domain separation | Different applications have been given distinguishable mathematical jurisdictions. |

SHA-3's sponge construction has a rate and a capacity.

The rate governs how much information is processed per permutation invocation.

The capacity contributes to its security bounds.

Performance and security have negotiated the allocation of internal state.

## X. Checksums: Cryptography's Misidentified Relatives

| Function | Description |
|---|---|
| Parity | One bit has been assigned responsibility for noticing certain errors. |
| CRC32 | Accidental transmission errors have been given a polynomial investigation. |
| Adler-32 | Arithmetic has been recruited into lightweight error detection. |
| xxHash | Your data has been identified rapidly, without cryptographic ambitions. |
| MurmurHash | Hash-table distribution has received practical consideration. |
| SplitMix64 | Integer mixing with no claim to cryptographic security. |
| SipHash | Hash-table-oriented keyed hashing with defensive security objectives. |
| SHA-256 | An actual cryptographic hash function has arrived. |

A checksum is not a digital signature.

A hash table hash is not necessarily a cryptographic hash.

A cryptographic hash is not necessarily a MAC.

A MAC is not a public-key signature.

The programmer has encountered four different things called "hashing."

The documentation has become essential.

## XI. MACs: The Fingerprint Has Acquired Authorization

A message authentication code uses a secret key to authenticate a message.

Anyone possessing the appropriate key can generate and verify the authentication code.

| Construction | Description |
|---|---|
| HMAC | Hashing has been surrounded by carefully designed keyed structure. |
| CMAC | A block cipher has acquired authentication responsibilities. |
| Poly1305 | Polynomial arithmetic has been recruited into message authentication. |
| GMAC | GCM's authentication mechanism has arrived without message encryption. |
| KMAC | Keccak has acquired keyed authentication responsibilities. |
| CBC-MAC | Block chaining has acquired authentication duties under specific message-domain requirements. |

### HMAC

Conceptually:

$$
\mathrm{HMAC}(K,M)=H\bigl((K'\oplus\mathrm{opad})\mathbin{\|}H((K'\oplus\mathrm{ipad})\mathbin{\|}M)\bigr)
$$

The normalized key is combined with distinct inner and outer padding constants.

The message is processed through the inner hash.

The result is processed through the outer hash.

This is not equivalent to merely concatenating a secret key with a message and hashing the result.

The standardized construction exists for reasons.

The programmer would benefit from respecting those reasons.

### MAC versus signature

A MAC establishes authenticity among parties possessing the shared secret.

A digital signature can be verified using public information without granting signing authority.

Bob can verify Alice's MAC.

Bob may also be able to generate Alice's MAC.

The legal department has identified a distinction.

## XII. RSA: Multiplication Has Become a Security Assumption

RSA uses modular exponentiation over a modulus constructed from large primes.

Its historical appeal is substantial.

Its mathematical presentation is comparatively compact.

Its secure implementation is considerably less compact.

### The textbook construction

Choose distinct primes p and q.

Compute:

`n = pq`

`φ(n) = (p−1)(q−1)`

Choose a public exponent e coprime to φ(n).

Compute a private exponent d satisfying:

$$
ed\equiv 1\pmod{\varphi(n)}
$$

The basic mathematical transformations are:

$$
c=m^e\bmod n
$$

$$
m=c^d\bmod n
$$

This describes textbook RSA arithmetic, not a secure standalone encryption scheme.

### The security distinction

Factoring the modulus is sufficient to recover the conventional private-key information.

The general RSA inversion problem is not known to be equivalent to factoring in all relevant settings.

The mathematical assumption is more nuanced than:

"Multiplication is easy, division is hard."

Ordinary division is doing perfectly well.

| Component | Description |
|---|---|
| p and q | Two integers with confidential organizational identities. |
| n | Their publicly announced corporate merger. |
| e | The public exponent. Frequently 65537. |
| d | The confidential exponent. |
| φ(n) | Administrative information derived from the factorization. |
| CRT | Private operations have been divided into smaller mathematical jurisdictions. |
| OAEP | RSA encryption has acquired a standardized encoding construction. |
| PSS | RSA signatures have acquired a probabilistic encoding construction. |

### The padding problem

Raw RSA is a deterministic algebraic transformation.

Secure encryption requires an appropriate construction around it.

Secure signatures require an appropriate signature encoding.

The mathematics is a primitive.

The application requires a scheme.

The programmer has mistaken a modular exponentiation function for a complete cryptographic system.

The standards committee would like a word.

## XIII. Diffie–Hellman: Public Negotiation of Private Information

Alice and Bob agree on suitable public group parameters.

Alice chooses a private exponent a.

Bob chooses a private exponent b.

They exchange public values:

`A = g^a`

`B = g^b`

Each computes the same group element:

$$
B^a=A^b=g^{ab}
$$

The equality follows from the group structure.

The security depends on the chosen group, appropriate hardness assumptions, and the surrounding protocol.

### The authentication problem

Basic Diffie–Hellman does not establish who supplied the public values.

A shared secret can be established without establishing the other party's identity.

The mathematical agreement has succeeded.

The social agreement has not been verified.

### The assumption department

| Assumption | Description |
|---|---|
| DLP | Recover the exponent from the appropriate public group elements. |
| CDH | Compute the shared group element from the public contributions. |
| DDH | Distinguish the genuine shared group element from an appropriate random alternative. |
| Ephemeral DH | Temporary private contributions have been introduced for session-specific secrecy. |
| Authenticated DH | The public contributions have acquired identity verification. |

These assumptions are not interchangeable in every group.

The group selection matters.

The mathematics department has issued additional paperwork.

## XIV. Elliptic Curves: Geometry That Does Not Look Particularly Elliptical

Elliptic-curve cryptography uses algebraic groups associated with elliptic curves.

A familiar short Weierstrass form is:

$$
y^2=x^3+ax+b
$$

Over an appropriate field, with a nonsingularity condition.

The points, together with a distinguished identity element, form an abelian group under the relevant addition law.

The curve is not an ellipse.

The naming department has historical reasons.

| Concept | Description |
|---|---|
| Point at infinity | The group has acquired an identity element with unconventional accommodation. |
| Point addition | Two geometric participants establish a third participant. |
| Point doubling | A participant has been added to itself. |
| Scalar multiplication | Repeated group addition has acquired efficient algorithms. |
| ECDLP | Scalar multiplication has declined to provide convenient reverse directions. |
| Generator | The designated starting point for the relevant subgroup. |
| Cofactor | The full group and selected subgroup have different population sizes. |
| Curve order | Official mathematical population. |
| Projective coordinates | Expensive field inversions have been exchanged for additional coordinate paperwork. |
| Montgomery ladder | Scalar multiplication has acquired a regular computational schedule. |

### The computational asymmetry

Given a suitable point P and a scalar k, computing:

`Q = kP`

is efficient.

Recovering k from P and Q is believed to be computationally difficult for appropriately selected groups.

The multiplication is not ordinary multiplication of coordinates.

It is repeated application of the elliptic-curve group operation.

The notation has concealed an entire mathematical institution.

### Major curves and systems

| Name | Description |
|---|---|
| P-256 | A widely standardized curve with substantial existing infrastructure. |
| P-384 | The security target has acquired additional coordinate space. |
| P-521 | The bit length has declined to be a conventional power of two. |
| secp256k1 | Cryptocurrency has adopted a curve with relatively simple parameters. |
| Curve25519 | Curve design has emphasized efficient and robust implementation. |
| X25519 | Curve25519 has been assigned key-agreement responsibilities. |
| Ed25519 | Edwards-curve arithmetic has acquired signature responsibilities. |
| X448 | The Montgomery-curve family has acquired a larger security target. |
| Ed448 | The Edwards-curve signature family has done likewise. |
| BLS12-381 | Pairing-friendly geometry has arrived with substantial mathematical paperwork. |

### The naming problem

Curve25519 is a curve.

X25519 is a specified scalar-multiplication function used for key agreement.

Ed25519 is a signature scheme using a related Edwards-curve representation.

They are not three interchangeable names for one algorithm.

The number 25519 has acquired a surprisingly large professional network.

## XV. Digital Signatures: Mathematical Approval

| Scheme | Description |
|---|---|
| RSA-PSS | Modular exponentiation has acquired standardized signature encoding. |
| DSA | Discrete logarithms have been recruited into signature responsibilities. |
| ECDSA | DSA has relocated to elliptic-curve groups. |
| EdDSA | Edwards curves have acquired a modern signature construction. |
| Schnorr | A comparatively elegant discrete-logarithm signature architecture. |
| BLS | Pairings have enabled compact signatures and useful aggregation properties. |
| ML-DSA | Lattice mathematics has acquired standardized signature responsibilities. |
| SLH-DSA | Hash-based signatures have accepted substantial size and performance tradeoffs. |

### Signing is not encryption with the private key

This description is sometimes used as a historical simplification of RSA.

It is not a correct general explanation of digital signatures.

ECDSA does not encrypt a message with a private key.

Ed25519 does not encrypt a message with a private key.

A signature scheme has its own signing and verification algorithms.

The conceptual model has outlived its educational usefulness.

### Signature nonces

Some signature schemes require a per-signature secret scalar with strict generation requirements.

Poor randomness or inappropriate reuse can invalidate the intended security guarantees.

Deterministic signature constructions can reduce dependence on fresh signing randomness.

They do not eliminate every implementation concern.

The private key was securely generated.

The signing process still has responsibilities.

### Signature encoding

| Format | Description |
|---|---|
| DER | ASN.1 has supplied a structured binary representation. |
| Raw r and s | Two mathematical values have been concatenated according to an agreed format. |
| Compact signature | The representation has acquired size-related priorities. |
| Recoverable signature | Additional information supports public-key recovery in applicable schemes. |

The signature is mathematically valid.

The verifier expects a different encoding.

The signature is administratively invalid.

## XVI. Randomness: The Universe Must Cooperate

Cryptography requires unpredictable values for numerous purposes.

Ordinary pseudorandom number generators are frequently designed for simulation, statistical quality, or speed.

Cryptographic generators have additional unpredictability requirements.

| Generator or concept | Description |
|---|---|
| `rand()` | The C standard library has provided historical entertainment. |
| Mersenne Twister | Excellent statistical ambitions. No cryptographic unpredictability guarantee. |
| SplitMix64 | Efficient mixing. Not a cryptographic generator. |
| PCG | General-purpose randomness with carefully considered statistical properties. |
| CSPRNG | Future outputs should remain computationally unpredictable under the relevant assumptions. |
| TRNG | Physical phenomena have been recruited into randomness generation. |
| Entropy | Quantified uncertainty, not merely visual disorder. |
| DRBG | Deterministic generation with cryptographic security objectives. |
| Seed | The generator's initial confidential administrative condition. |
| Reseeding | Additional entropy has entered the institution. |
| `getrandom()` | Linux has been asked to supply cryptographically suitable randomness. |
| `std::random_device` | The C++ implementation has been asked about its randomness facilities. Results depend on the implementation. |

### Competitive programming versus cryptography

```cpp
mt19937_64 rng(
    chrono::steady_clock::now()
        .time_since_epoch().count());
```

For randomized treap priorities, this may be entirely reasonable.

For generating cryptographic private keys, it is not an appropriate construction.

The clock is not a cryptographic entropy source.

Mersenne Twister is not a CSPRNG.

The programmer has reused their competitive programming template.

The cryptography department has objected.

### The distinction

Statistical randomness asks whether outputs exhibit suitable statistical properties.

Cryptographic unpredictability asks whether an adversary can feasibly predict information about outputs under the relevant model.

A sequence may appear random.

Its future values may still be predictable to someone with sufficient knowledge of its state.

Looking random is not a security proof.

## XVII. Nonces, IVs, and Salts: Three Different Administrative Identifiers

| Value | Purpose |
|---|---|
| Nonce | A value satisfying the uniqueness or other requirements of its construction. |
| IV | An initialization value whose required properties depend on the encryption mode. |
| Salt | A value that distinguishes password-hashing or related derivation instances. |
| Pepper | An additional secret used in certain password-storage designs. |
| Counter | A numerical sequence used to distinguish successive operations. |
| Challenge | A protocol value used to establish freshness or other verification properties. |
| Context | Information that distinguishes applications, sessions, or purposes. |

These values are not automatically interchangeable.

A nonce does not universally need to be secret.

A nonce does not universally need to be random.

An IV's requirements depend on the construction.

A password salt is normally stored alongside the resulting hash.

A pepper is intended to remain secret.

The programmer has declared all five variables as `random_string`.

The type system has failed to express their semantic differences.

### Nonce management

Some schemes require uniqueness under a particular key.

Some have additional unpredictability requirements.

Some tolerate certain misuse conditions better than others.

The correct approach depends on the scheme.

The word "nonce" does not constitute an implementation specification.

## XVIII. Key Derivation: One Secret, Several Departments

A key derivation function produces suitable key material from input secrets and relevant context.

Different cryptographic applications frequently require distinct keys.

| Function | Description |
|---|---|
| HKDF | Extract uncertainty into suitable key material, then expand it into specialized descendants. |
| PBKDF2 | Password processing has acquired configurable computational repetition. |
| bcrypt | Password guessing has been subjected to an expensive key schedule. |
| scrypt | Password guessing has acquired memory responsibilities. |
| Argon2 | Password guessing has been placed under memory, time, and parallelism constraints. |
| SP 800-108 KDF | Key derivation has acquired extensive standards paperwork. |

### HKDF

HKDF has two conceptual stages.

**Extract:** Process the input keying material and salt into a pseudorandom key.

**Expand:** Derive output key material using context information and the desired output length.

The same input secret can produce separate keys for separate purposes through appropriate context labels.

For example:

- Client-to-server encryption.
- Server-to-client encryption.
- Session authentication.
- Exported application key material.

The original secret has acquired an organizational chart.

### Passwords are not ordinary keys

Human-generated passwords generally contain much less unpredictability than uniformly generated cryptographic keys.

A fast hash function does not make a weak password strong.

Password hashing intentionally increases the cost of testing guesses.

The programmer has selected SHA-256 because it is secure.

SHA-256 is also very fast.

In this particular application, speed is not the desired feature.

## XIX. Password Storage: Authentication Without Remembering the Password

| Method | Description |
|---|---|
| Plaintext | The database contains the answer to the authentication question. |
| Reversible encryption | The database contains recoverable answers and requires separate key protection. |
| Unsalted fast hash | Passwords have fingerprints, but identical passwords remain administratively related. |
| Salted fast hash | Identical passwords receive different representations, but guessing remains inexpensive. |
| PBKDF2 | Guessing has acquired repeated computational work. |
| bcrypt | Guessing has acquired a deliberately expensive initialization procedure. |
| scrypt | Guessing has acquired substantial memory obligations. |
| Argon2id | Guessing has acquired configurable resource obligations and a hybrid memory-access design. |

### The salt

A salt distinguishes password-hashing instances.

Two users with the same password should ordinarily receive different stored representations.

The salt does not need to be confidential.

Its purpose is not to increase the password's inherent entropy.

Its purpose is to prevent inappropriate sharing of computational work across independently salted instances.

### Argon2's resource parameters

| Parameter | Description |
|---|---|
| Memory cost | How much working accommodation does one computation require? |
| Time cost | How much repeated processing is required? |
| Parallelism | How has the work been divided among computational lanes? |
| Output length | How much derived material is produced? |

Parameter selection must consider the deployment's hardware, authentication workload, and applicable guidance.

The authentication server would like to make guessing expensive.

The authentication server would also like to remain operational.

The resource budget has become a negotiation.

## XX. Cryptographic Protocols: Distrust Across a Network

The [protocols installment](protocols-but-passive-aggressive.html) established that networking involves computers attempting to communicate.

Cryptographic protocols involve computers attempting to communicate while assuming that the communication infrastructure may be actively hostile.

| Protocol | Description |
|---|---|
| TLS | Establish an authenticated, confidential communication channel under the relevant configuration. |
| SSH | Establish a protected channel and acquire responsibility for remote administration. |
| IPsec | Network-layer communication has acquired cryptographic policy infrastructure. |
| WireGuard | A VPN has been constructed around a comparatively focused cryptographic design. |
| Noise | Secure channel establishment has acquired composable handshake patterns. |
| Signal Protocol | Messaging has acquired asynchronous key establishment and evolving session keys. |
| Kerberos | Identity has acquired tickets, and tickets have acquired additional tickets. |
| PAKE | Establish authenticated key material using a shared password without simply transmitting the password. |
| OPAQUE | Password authentication has acquired an augmented oblivious construction. |
| WebAuthn | Website authentication has acquired origin-bound public-key credentials. |

### TLS 1.3

TLS 1.3 combines several distinct responsibilities:

- Negotiation of protocol parameters.
- Key establishment.
- Authentication where applicable.
- Transcript integrity.
- Key derivation.
- Authenticated record protection.

The protocol is not merely AES applied to HTTP.

It is an organized collection of cryptographic constructions with carefully specified interactions.

### Forward secrecy

When a suitable ephemeral key exchange is used and temporary secrets are appropriately erased, compromise of a long-term authentication key should not automatically reveal previously established session keys.

The past has been granted limited independence from the present.

The [filesystem installment](filesystems-but-existential.html) has discovered a cryptographic interpretation of historical isolation.

### Ratcheting

A ratcheting protocol evolves key material as communication progresses.

Different constructions can provide forward secrecy and, under appropriate conditions, recovery from certain compromises.

The session has acquired a cryptographic concept of time.

Previous keys are no longer necessarily available.

Future keys may depend on fresh contributions.

The secret has become a moving administrative target.

## XXI. Public Key Infrastructure: Trust Has Been Outsourced

Public-key cryptography allows verification using public information.

It does not automatically establish that the public information belongs to the intended party.

The public key must acquire an identity.

PKI addresses this through certificates, trust anchors, and validation procedures.

| Component | Description |
|---|---|
| Certificate | A signed statement associating a public key with specified information. |
| Certificate authority | An organization trusted to make certain identity-related statements. |
| Root CA | A trust anchor whose authority is established externally. |
| Intermediate CA | Trust has been delegated to another department. |
| Certificate chain | Several signed statements have established a path to a trust anchor. |
| CSR | A public key has applied for administrative recognition. |
| SAN | The certificate has listed relevant identities. |
| Expiration | Trust has been granted a scheduled administrative endpoint. |
| CRL | A list of credentials whose approval has been withdrawn. |
| OCSP | Ask about the current revocation status of a particular certificate. |
| Certificate Transparency | Certificate issuance has acquired publicly auditable records. |
| ACME | Certificate issuance and renewal have been subjected to automation. |

### The root certificate

A root certificate is commonly self-signed.

Its self-signature does not independently establish that the root is trustworthy.

Trust comes from its designation as a trust anchor.

The signature establishes a mathematical relationship.

The trust store establishes the administrative relationship.

### Certificate validation

A valid signature is only one component of certificate validation.

Identity matching, validity periods, chain constraints, key usage, and applicable policy also matter.

The certificate is mathematically valid.

It belongs to somebody else.

The browser has declined the introduction.

## XXII. Encoding: The Information Is Wearing Different Clothes

| Encoding | Description |
|---|---|
| Hexadecimal | Each byte has acquired two printable characters. |
| Base32 | Binary information has been granted a relatively transcription-friendly alphabet. |
| Base64 | Binary information has acquired approximately 33% additional printable accommodation. |
| Base64url | Base64 has negotiated compatibility with URLs. |
| Base58 | Several visually ambiguous characters have been dismissed. |
| ASCII armor | Binary cryptographic material has acquired a textual uniform. |
| PEM | Base64 has acquired ceremonial header and footer lines. |
| DER | ASN.1 has selected a canonical binary encoding arrangement. |
| BER | ASN.1 has retained additional representational flexibility. |
| JWK | Cryptographic keys have acquired JSON paperwork. |
| CBOR | Structured information has acquired compact binary accommodation. |

### Base64

```text
SGVsbG8=
```

decodes to:

```text
Hello
```

There is no secret key.

There is no cryptographic security assumption.

There is no meaningful computational barrier.

The message has changed clothes.

It has not entered witness protection.

### JWT

A JSON Web Token is a token format.

A signed JWT commonly contains encoded headers and claims that remain readable.

A token can also use encryption through an appropriate construction.

The presence of three dot-separated strings does not establish confidentiality.

The programmer has placed confidential information into a signed token.

The signature is functioning exactly as designed.

The programmer misunderstood what was purchased.

## XXIII. Side Channels: The Implementation Has Been Gossiping

A cryptographic algorithm is often analyzed through its mathematical inputs and outputs.

A physical implementation has additional observable behavior.

Execution time.

Memory access patterns.

Power consumption.

Electromagnetic emissions.

The mathematical model has acquired a physical body of evidence.

| Channel | Description |
|---|---|
| Timing | Execution duration has disclosed additional information. |
| Cache | Memory-access behavior has acquired observable consequences. |
| Branch prediction | The processor's expectations have become relevant to confidentiality. |
| Power analysis | Electrical consumption has acquired statistical significance. |
| Electromagnetic analysis | Computation has acquired unintended broadcast characteristics. |
| Fault analysis | Abnormal computation has revealed information beyond the intended interface. |
| Error messages | Failure conditions have become excessively informative. |
| Compression side channels | Output length has disclosed relationships between inputs. |

### Constant-time implementation

Constant-time cryptographic programming aims to prevent relevant execution behavior from depending on secret information.

This commonly involves avoiding secret-dependent branches and secret-dependent memory accesses.

It does not mean that every operation on every machine literally takes identical wall-clock time.

The security property concerns observable dependencies under the applicable model.

### The compiler problem

The programmer writes code intended to avoid secret-dependent behavior.

The compiler transforms the code.

The processor executes the transformed instructions using complex microarchitectural machinery.

The source-level intention does not automatically establish the final security property.

The [compiler installment](compilers-but-judgmental.html) has been summoned as a witness.

### Countermeasures

| Technique | Description |
|---|---|
| Constant-time arithmetic | Secret values should not determine relevant execution behavior. |
| Blinding | Intermediate computations have acquired randomized protection. |
| Masking | Sensitive values have been represented through multiple randomized components. |
| Hardware instructions | Specialized processor facilities have assumed cryptographic responsibilities. |
| Fault detection | Computation must demonstrate appropriate internal consistency. |
| Uniform failure handling | Different confidential failure conditions should not disclose unnecessary distinctions. |

Side-channel resistance is an implementation property.

A security proof for the abstract primitive does not automatically provide it.

## XXIV. Zero-Knowledge Proofs: I Know Something. No, You May Not See It.

A zero-knowledge proof allows a prover to convince a verifier that a statement is true without revealing additional information beyond what the relevant security definition permits.

Three central properties are:

| Property | Description |
|---|---|
| Completeness | An honest prover with a valid witness should convince the honest verifier. |
| Soundness | A dishonest prover should not feasibly establish a false statement. |
| Zero knowledge | The verifier should not learn additional information beyond the intended statement. |

### The vocabulary

| Concept | Description |
|---|---|
| Statement | The claim under investigation. |
| Witness | Information establishing the claim. |
| Prover | The individual possessing the relevant evidence. |
| Verifier | The individual requesting mathematical reassurance. |
| Commitment | Evidence has been fixed without necessarily being revealed. |
| Challenge | The verifier has issued a mathematical question. |
| Response | The prover has supplied the corresponding evidence. |
| Simulator | The proof transcript can be reproduced under the relevant zero-knowledge definition without the confidential witness. |
| Extractor | A theoretical mechanism used in certain proofs of knowledge. |

### Major proof systems

| System | Description |
|---|---|
| Sigma protocol | Commitment, challenge, response. Distrust in three acts. |
| Fiat–Shamir | The interactive challenge has been replaced through a hash-based transformation under appropriate assumptions. |
| zk-SNARK | The proof has become succinct and noninteractive under its construction's assumptions. |
| zk-STARK | Transparent proof infrastructure has acquired scalability ambitions. |
| Bulletproofs | Short proofs without a conventional trusted setup, with particular efficiency tradeoffs. |
| Groth16 | Extremely compact proofs have acquired setup requirements. |
| PLONK | Arithmetic circuits have acquired flexible constraint-system infrastructure. |
| Halo | Recursive proof composition has acquired substantial engineering attention. |
| FRI | Polynomial proximity testing has acquired proof-system responsibilities. |

### Arithmetic circuits

A computation can be represented as constraints over field elements.

The prover establishes that the relevant constraints are satisfied.

The verifier checks the resulting proof rather than necessarily repeating the entire computation.

The program has become algebra.

The algebra has become a proof.

The proof has become a protocol.

The original program would like to know why its compilation pipeline now requires a mathematics PhD.

## XXV. Commitments and Secret Sharing: Trust Has Been Partitioned

### Commitment schemes

A commitment scheme allows a party to commit to a value and reveal it later.

Two central properties are:

**Hiding:** The commitment should not reveal the value prematurely.

**Binding:** The committing party should not be able to change the committed value improperly.

| Scheme | Description |
|---|---|
| Hash-based commitment | A value and suitable randomness have acquired a cryptographic fingerprint. |
| Pedersen commitment | Group arithmetic has negotiated hiding and binding properties. |
| Polynomial commitment | An entire polynomial has acquired a compact commitment with evaluation-verification capabilities. |
| Merkle commitment | A collection of values has acquired a hierarchical fingerprint. |

### Shamir secret sharing

A secret can be represented as the constant coefficient of a random polynomial over a suitable finite field.

Participants receive evaluations of that polynomial at distinct nonzero points.

A sufficient number of evaluations allows reconstruction through interpolation.

Fewer than the threshold reveal no information about the secret under the standard construction's assumptions.

The secret has been placed under collective administrative control.

### The terminology

| Concept | Description |
|---|---|
| Threshold | The minimum required number of cooperating participants. |
| Share | A participant's portion of the mathematical arrangement. |
| Reconstruction | Sufficient participants have attended the meeting. |
| Verifiable secret sharing | Participants would like evidence that the distributed shares are consistent. |
| Distributed key generation | The secret key has been established without necessarily granting one participant possession of the entire key. |
| Threshold signature | Signing authority has been distributed among multiple participants. |

Nobody has been trusted with everything.

Several people must now coordinate.

Security has acquired a scheduling problem.

## XXVI. Merkle Trees: Data Structures Have Entered Cryptography

A Merkle tree organizes cryptographic hashes hierarchically.

Leaves represent data or appropriately encoded data hashes.

Internal nodes represent hashes of their children.

The root commits to the organized collection.

| Component | Description |
|---|---|
| Leaf | An individual record has acquired a fingerprint. |
| Internal node | Two subordinate fingerprints have acquired a joint fingerprint. |
| Root | The entire organization has acquired a single commitment. |
| Inclusion proof | Establish that a particular record belongs to the committed arrangement. |
| Consistency proof | Establish an appropriate relationship between historical committed arrangements. |
| Sparse Merkle tree | The possible address space has become considerably larger than the occupied population. |
| Merkle DAG | Shared content has been organized through hash-addressed relationships. |

For a balanced binary Merkle tree, an ordinary inclusion proof contains O(log n) sibling hashes.

The verifier does not need every record.

The verifier needs the record, the relevant authentication path, and an appropriately trusted root.

### Domain separation

A construction may distinguish leaf hashing from internal-node hashing through separate prefixes or another unambiguous encoding.

The same hash function has been assigned two responsibilities.

Those responsibilities should not be confused.

The [data structures installment](data-structures-but-dysfunctional.html) has acquired a cryptographic invariant.

## XXVII. Homomorphic Encryption: Arithmetic Without Authorization

Ordinary encryption protects information from unauthorized interpretation.

Homomorphic encryption permits certain computations over encrypted information.

Conceptually:

$$
\operatorname{Decrypt}(\operatorname{Evaluate}(f,\operatorname{Encrypt}(x)))=f(x)
$$

The evaluator can compute an encrypted result without necessarily learning the underlying inputs.

| Scheme or category | Description |
|---|---|
| Partially homomorphic encryption | One family of operations has received confidential computational authorization. |
| Somewhat homomorphic encryption | Several operations are permitted within a limited computational budget. |
| Leveled homomorphic encryption | A predetermined circuit depth has been accommodated. |
| Fully homomorphic encryption | Arbitrary supported circuits can be evaluated through the appropriate construction. |
| Paillier | Additive homomorphism has acquired public-key encryption responsibilities. |
| BFV | Exact modular arithmetic has acquired encrypted computational infrastructure. |
| BGV | Leveled encrypted arithmetic has acquired sophisticated noise management. |
| CKKS | Approximate numerical computation has acquired encrypted representation. |
| TFHE | Encrypted Boolean and related computations have acquired specialized bootstrapping machinery. |

### Noise

Many lattice-based homomorphic constructions contain controlled mathematical noise.

Operations can increase the noise.

Excessive noise can interfere with correct decryption.

| Technique | Description |
|---|---|
| Relinearization | Multiplication has increased ciphertext complexity. Restore a more manageable representation. |
| Modulus switching | The ciphertext has moved to a different numerical jurisdiction. |
| Rescaling | Approximate arithmetic has acquired scale-management responsibilities. |
| Bootstrapping | The ciphertext has undergone an encrypted refresh procedure. |
| Multiplicative depth | How many dependent multiplication layers must the construction accommodate? |

The programmer would like to add two numbers privately.

The mathematics department has introduced a noise budget.

The hardware department has requested additional memory.

The cloud provider has submitted an invoice.

## XXVIII. Secure Multiparty Computation: Group Projects with Formal Distrust

Secure multiparty computation allows participants to jointly compute a function of their private inputs while limiting what is revealed according to the protocol's security model.

| Concept | Description |
|---|---|
| Secret sharing | The input has been divided into individually insufficient components. |
| Garbled circuit | Boolean computation has acquired encrypted evaluation machinery. |
| Oblivious transfer | Information selection has acquired privacy requirements on both sides. |
| Beaver triple | Multiplication has acquired preprocessed correlated randomness. |
| Honest-but-curious adversary | Participants follow the protocol while investigating everything they are permitted to observe. |
| Malicious adversary | Participants may deviate from the protocol. |
| Honest majority | The security model assumes sufficient participants behave honestly. |
| Dishonest majority | The protocol has accepted a more difficult organizational environment. |
| Communication complexity | The network has received substantial computational responsibilities. |

The participants would like to calculate a shared statistic.

They do not want to reveal their individual contributions.

The protocol can provide the intended privacy properties.

The participants still need to consider what the final statistic itself reveals.

Cryptography can protect the computation.

It cannot make an inherently revealing output uninformative.

## XXIX. Post-Quantum Cryptography: A Future Computer Has Caused Present Paperwork

A sufficiently capable fault-tolerant quantum computer could threaten widely deployed public-key systems based on factoring and discrete logarithms.

Such a computer is not equivalent to the quantum devices currently available for ordinary experimentation.

Nevertheless, migration planning is important because cryptographic infrastructure changes slowly.

| Algorithm or concept | Description |
|---|---|
| Shor's algorithm | Factoring and discrete logarithms have received an unfortunate quantum complexity assessment. |
| Grover's algorithm | Generic search has acquired a quadratic quantum speedup under the relevant model. |
| Lattice cryptography | High-dimensional geometry has acquired security responsibilities. |
| Code-based cryptography | Error-correcting codes have acquired confidential organizational properties. |
| Hash-based signatures | Hash functions have accepted public-key signature responsibilities. |
| Multivariate cryptography | Polynomial systems have been recruited into security assumptions. |
| Isogeny-based cryptography | Relationships between elliptic curves have acquired cryptographic ambitions and substantial research uncertainty. |
| Hybrid key establishment | Classical and post-quantum mechanisms have been combined during the migration period. |
| Crypto agility | The infrastructure has acknowledged that algorithms may eventually require replacement. |

### Standardized post-quantum algorithms

| Standard | Algorithm | Description |
|---|---|---|
| FIPS 203 | ML-KEM | Module-lattice-based key encapsulation. Derived from Kyber. |
| FIPS 204 | ML-DSA | Module-lattice-based digital signatures. Derived from Dilithium. |
| FIPS 205 | SLH-DSA | Stateless hash-based digital signatures. Derived from SPHINCS+. |

These constructions solve different cryptographic problems.

ML-KEM establishes shared key material.

ML-DSA and SLH-DSA provide digital signatures.

The acronym department has produced three similarly named standards.

The programmer must still select the correct one.

### KEMs

A key encapsulation mechanism provides operations conceptually resembling:

`KeyGen() → (pk, sk)`

`Encaps(pk) → (ciphertext, shared_secret)`

`Decaps(sk, ciphertext) → shared_secret`

The shared secret is subsequently used through an appropriate key-derivation and encryption arrangement.

The public-key mechanism has not been asked to encrypt the entire 4 GB video file.

Symmetric cryptography remains employed.

## XXX. Lattice Cryptography: Geometry with Too Many Dimensions

A lattice consists of integer linear combinations of basis vectors.

Different bases can describe the same lattice.

Some bases are geometrically convenient.

Others are considerably less convenient.

High-dimensional lattice problems provide the foundations for several modern cryptographic constructions.

| Concept | Description |
|---|---|
| Lattice basis | A set of vectors has established a discrete mathematical territory. |
| Determinant | The fundamental region has acquired a volume measurement. |
| Shortest vector problem | Locate a shortest nonzero lattice vector. |
| Closest vector problem | Find a lattice point closest to a specified target. |
| LWE | Linear equations have acquired deliberately introduced uncertainty. |
| Ring-LWE | Learning with Errors has acquired polynomial-ring structure. |
| Module-LWE | The construction has acquired module structure and associated efficiency tradeoffs. |
| SIS | Find a suitably short integer relation satisfying modular constraints. |
| LLL | A lattice basis has been subjected to polynomial-time organizational improvement. |
| BKZ | Basis reduction has acquired block-wise computational ambitions. |
| NTT | Polynomial multiplication has received fast transform infrastructure. |

### Learning with Errors

A simplified conceptual relation is:

$$
b=As+e\pmod q
$$

A is public mathematical information.

s is a secret.

e is a suitably distributed error term.

Without the error term, the system resembles ordinary modular linear algebra.

With the error term, appropriately parameterized instances give rise to the relevant computational hardness assumptions.

The linear algebra department has introduced uncertainty deliberately.

### Number-theoretic transform

The NTT is a finite-field relative of the discrete Fourier transform.

It can accelerate polynomial multiplication in suitable algebraic settings.

The competitive programming community already knows this machinery.

The cryptography community has given it security-sensitive implementation requirements.

The butterfly operation has acquired a threat model.

## XXXI. Cryptanalysis: Mathematics Investigates Mathematics

Cryptanalysis studies the security of cryptographic systems.

It examines whether the stated security objectives hold under the relevant assumptions and available adversarial capabilities.

| Technique | Description |
|---|---|
| Exhaustive search | Investigate the entire relevant possibility space. |
| Frequency analysis | Statistical structure has survived the transformation. |
| Differential cryptanalysis | Study how input differences propagate through a construction. |
| Linear cryptanalysis | Investigate useful approximate linear relationships. |
| Integral cryptanalysis | Collections of related inputs have acquired aggregate statistical significance. |
| Algebraic cryptanalysis | The construction has been represented as mathematical constraints. |
| Meet-in-the-middle | A computational problem has been reorganized around intermediate values. |
| Time-memory tradeoff | Computational work and storage have negotiated responsibilities. |
| Generic group algorithms | Investigate hardness without relying on special group representations. |
| Index calculus | Certain algebraic structures permit specialized discrete-logarithm techniques. |
| Lattice reduction | A geometrically inconvenient basis has been reorganized. |
| Statistical distinguishers | The output has failed to behave sufficiently like the intended idealization. |

### What does "broken" mean?

| Result | Meaning |
|---|---|
| Theoretical weakness | A security property has been weakened under some model or assumptions. |
| Reduced-round result | A simplified version of the construction has been analyzed. |
| Better-than-generic result | The relevant task can be performed more efficiently than the generic baseline. |
| Practical break | The security objective can be violated with realistically available resources under the stated conditions. |
| Implementation vulnerability | A particular realization fails despite the underlying construction potentially remaining secure. |
| Protocol vulnerability | Secure primitives have been combined into an insecure overall arrangement. |

These are not equivalent announcements.

A reduced-round result is not automatically a practical break of the full standardized algorithm.

An implementation vulnerability is not automatically a mathematical failure of the primitive.

The research paper has established a precise result.

The headline has established a considerably broader result.

## XXXII. Historical Cryptographic Failures: The Mathematics Was Not Always Responsible

| Incident or system | General lesson |
|---|---|
| WEP | Secure wireless networking requires sound protocol design, not merely an encryption primitive. |
| MD5 collision failures | Collision resistance can deteriorate as cryptanalytic techniques improve. |
| SHA-1 collision failures | Long-deployed hash functions eventually require migration. |
| Debian OpenSSL randomness incident | Small implementation changes can catastrophically reduce key-generation uncertainty. |
| Historical ECDSA nonce failures | Signature generation requires more than a correctly generated private key. |
| Heartbleed | Memory-safety failures can expose secrets without defeating the underlying cryptography. |
| POODLE | Legacy protocol behavior and downgrade compatibility can undermine modern security expectations. |
| ROCA | Structured key-generation methods can introduce unexpected mathematical weaknesses. |
| Dual_EC_DRBG controversy | Parameter provenance and trust assumptions deserve scrutiny. |
| SIKE cryptanalysis | Promising mathematical assumptions remain subject to further research. |

### The recurring pattern

The encryption algorithm was strong.

The signature algorithm was standardized.

The key length was sufficient.

The implementation mishandled memory.

Or the random generator was defective.

Or the protocol permitted obsolete behavior.

Or the identity verification was incomplete.

The cryptographic primitive has been acquitted.

The system has not.

## XXXIII. Cryptographic Libraries: Please Do Not Reinvent the Institution

| Library | Description |
|---|---|
| OpenSSL | Cryptographic infrastructure with an extensive historical and compatibility surface. |
| LibreSSL | OpenSSL's historical complexity has been subjected to an alternative development direction. |
| BoringSSL | A particular deployment ecosystem has selected its own cryptographic infrastructure. |
| libsodium | The interface would prefer that you make fewer dangerous architectural decisions. |
| Botan | C++ has acquired substantial cryptographic facilities. |
| Crypto++ | C++ has acquired an extensive collection of cryptographic primitives and constructions. |
| RustCrypto | Cryptographic components have acquired Rust implementations and type-system ambitions. |
| ring | A focused cryptographic API with particular implementation and platform choices. |
| mbed TLS | Embedded systems have acquired cryptographic infrastructure. |
| wolfSSL | Resource-conscious deployments have acquired another TLS implementation ecosystem. |
| liboqs | Post-quantum experimentation and integration have acquired common library infrastructure. |
| GMP | Large integers have acquired efficient arithmetic. Not automatically secure cryptographic behavior. |

### The low-level API problem

A low-level cryptographic API may require the programmer to select:

- A primitive.
- A mode.
- A key size.
- A nonce strategy.
- An authentication mechanism.
- An encoding.
- A key derivation procedure.
- A verification procedure.
- A failure-handling policy.

Each decision may have security consequences.

A high-level API can constrain some of those decisions through a carefully designed interface.

The programmer has requested flexibility.

The security engineer has requested fewer opportunities for accidental protocol design.

### Big integers

The C++ standard library does not provide a general arbitrary-precision integer type.

Boost.Multiprecision, GMP, and other libraries can provide large-integer arithmetic.

Large-integer support does not automatically provide constant-time behavior, secure memory handling, or suitable randomness.

The arithmetic library has fulfilled its arithmetic responsibilities.

The programmer has assigned it additional responsibilities without consulting its documentation.

## XXXIV. Key Management: The Secret Has Acquired a Lifecycle

Generating a strong cryptographic key is one operation.

Managing that key securely throughout its lifetime is a considerably larger undertaking.

| Concept | Description |
|---|---|
| Key generation | Establish the secret using an appropriate process. |
| Key storage | Give the secret suitable confidential accommodation. |
| Key distribution | Deliver the secret or public information to the appropriate parties. |
| Key rotation | Establish a replacement according to the applicable lifecycle policy. |
| Key revocation | Withdraw authorization associated with a credential. |
| Key destruction | Remove access to key material where the system permits reliable destruction. |
| HSM | Cryptographic keys have been placed inside specialized hardware infrastructure. |
| TPM | Platform security has acquired hardware-backed facilities. |
| Secure enclave | Sensitive operations have been granted isolated execution infrastructure. |
| KMS | Key management has become a centralized service. |
| Envelope encryption | A data-encryption key has been protected by another key. |
| Key wrapping | Key material has acquired a dedicated protection construction. |
| Key escrow | A recovery authority has been granted carefully considered access. |

### Envelope encryption

Rather than encrypting every large object directly under a long-term master key, systems can use separate data-encryption keys.

Those keys are protected under an appropriate key-encryption key.

The architecture supports more manageable key hierarchies and lifecycle operations.

The secret has acquired another secret responsible for protecting it.

The organization has established middle management.

### The environment variable

The application reads a cryptographic secret from an environment variable.

This may be an appropriate delivery mechanism in some deployment arrangements.

It is not inherently a complete key-management system.

Process access, diagnostics, logging, deployment configuration, and secret rotation still require consideration.

The variable is named `SECRET_KEY`.

The operating system has not inferred a special confidentiality policy from its name.

## XXXV. Disk Encryption: The Filesystem Has Become Confidential

| Technology | Description |
|---|---|
| LUKS | Linux storage encryption has acquired standardized container metadata and key-management infrastructure. |
| dm-crypt | The block-device layer has acquired encryption responsibilities. |
| BitLocker | Windows storage encryption has acquired platform-integrated management. |
| FileVault | macOS storage encryption has acquired system-integrated management. |
| fscrypt | Filesystem-level encryption has acquired directory and file-related policy infrastructure. |
| XTS-AES | Storage encryption has acquired sector-dependent transformations. |
| TPM-backed unlocking | Storage access has acquired platform-state-related authorization mechanisms. |
| Recovery key | The secret has acquired an alternative administrative access procedure. |

### The unlocked-system distinction

Disk encryption protects stored information against relevant offline access scenarios.

Once the system is unlocked, authorized software can access decrypted information.

A compromised running system presents a different threat model.

The SSD is encrypted.

The operating system is currently using it.

These statements are entirely compatible.

### Encryption and backups

An encrypted backup protects confidentiality when appropriately configured.

It also introduces a key-recovery requirement.

The backup exists.

The backup is intact.

The decryption key has been lost.

The backup is now a mathematically protected historical artifact.

## XXXVI. Cryptocurrency: Distributed Distrust with Financial Consequences

| Concept | Description |
|---|---|
| Blockchain | Historical records have acquired hash-linked organizational structure. |
| Proof of work | Consensus participation has acquired computational resource requirements. |
| Proof of stake | Consensus participation has acquired economic commitments. |
| Wallet | Cryptographic key management with a financial user interface. |
| Seed phrase | Key recovery information has acquired a human-transcribable representation. |
| Merkle root | A collection of transactions has acquired a compact commitment. |
| Smart contract | Program execution has acquired distributed verification and persistent consequences. |
| Multisignature | Authorization requires multiple cryptographic approvals. |
| Threshold signature | Multiple participants jointly establish signing authority. |
| Zero-knowledge rollup | Transaction processing has acquired succinct validity-verification infrastructure. |
| Consensus | Participants would like to agree on the relevant state despite distributed uncertainty. |

A blockchain does not make every associated claim true.

It can establish that certain information was accepted according to the system's rules.

The information supplied to the system may still be inaccurate.

The consensus mechanism has agreed on the data.

The consensus mechanism has not independently investigated the universe.

### The wallet

A cryptocurrency wallet primarily manages the credentials and information required to interact with the relevant system.

The assets are represented by the system's state.

They are not ordinarily little encrypted coins stored inside the application.

The user has installed a wallet.

The terminology has concealed a distributed state-management problem.

## XXXVII. Cryptographic Engineering: Security Has Acquired Dependencies

| Failure mode | Description |
|---|---|
| Weak randomness | The secret was insufficiently unpredictable. |
| Nonce misuse | An administrative identifier did not satisfy its required properties. |
| Missing authentication | Confidentiality was purchased without integrity. |
| Incorrect verification | Mathematical evidence was received but not properly evaluated. |
| Key reuse across purposes | Several departments have been given the same confidential credentials. |
| Missing domain separation | Different protocol contexts have become mathematically ambiguous. |
| Secret-dependent behavior | The implementation has disclosed information through unintended observations. |
| Integer overflow | The mathematical field has been replaced by the machine's arithmetic without authorization. |
| Invalid input handling | The implementation has accepted an object outside the intended mathematical domain. |
| Unsafe serialization | Different messages have acquired indistinguishable or inconsistently interpreted representations. |
| Downgrade | The protocol has negotiated itself into an obsolete security arrangement. |
| Replay | Historical valid information has been accepted in an inappropriate present context. |
| Logging secrets | Confidential information has been transferred to the observability department. |
| Hardcoded keys | The secret has been included in the architectural plans. |
| Missing key rotation | The temporary security arrangement has become permanent infrastructure. |

### Testing cryptographic software

| Test | Description |
|---|---|
| Known-answer test | Verify that the implementation agrees with established reference results. |
| Round-trip test | Verify that corresponding operations reverse one another where intended. |
| Differential test | Compare against an independent implementation. |
| Negative test | Verify that invalid inputs and invalid authentication evidence are rejected. |
| Property-based test | Investigate mathematical and behavioral invariants over many generated inputs. |
| Fuzzing | Investigate the implementation's behavior under varied and unexpected inputs. |
| Timing analysis | Investigate whether secret-dependent behavior is observable. |
| Interoperability test | Establish that independently implemented institutions interpret the same paperwork consistently. |

A successful round-trip test does not establish cryptographic security.

An encryption function and decryption function can agree perfectly while providing no confidentiality whatsoever.

The test suite has established correctness of a particular relationship.

The security proof has not been replaced.

## XXXVIII. Security Levels: The Numbers Require Context

| Primitive | Relevant interpretation |
|---|---|
| AES-128 | Approximately 128-bit classical exhaustive-key-search security in the idealized interpretation. |
| AES-256 | Approximately 256-bit classical exhaustive-key-search security in the idealized interpretation. |
| SHA-256 | Approximately 128-bit generic collision resistance and 256-bit generic preimage resistance. |
| RSA-2048 | Commonly associated with approximately 112-bit classical security estimates. |
| RSA-3072 | Commonly associated with approximately 128-bit classical security estimates. |
| P-256 | Commonly associated with approximately 128-bit classical security estimates. |
| P-384 | Commonly associated with approximately 192-bit classical security estimates. |
| P-521 | Commonly associated with approximately 256-bit classical security estimates. |

These are conventional approximate security-strength comparisons, not guarantees against every conceivable attack.

A 256-bit elliptic-curve key and a 256-bit RSA modulus do not provide comparable security.

The number of bits is not a universal unit of cryptographic strength unless its interpretation is specified.

### The weakest component

A system uses:

- AES-256.
- A strong cryptographic hash.
- A modern authenticated encryption construction.
- A password with very little unpredictability.

The system's security cannot be inferred from the largest number in its marketing material.

The weakest relevant assumption has requested recognition.

## XXXIX. The Cryptographic Decision Matrix

| Requirement | Appropriate category |
|---|---|
| Protect application messages | Authenticated encryption |
| Verify accidental corruption | Appropriate checksum |
| Verify content against a trusted digest | Cryptographic hash |
| Authenticate messages using a shared secret | MAC |
| Provide publicly verifiable authenticity | Digital signature |
| Establish shared session keys | Authenticated key exchange or appropriate KEM-based protocol |
| Store password verifiers | Dedicated password-hashing construction |
| Derive separate session keys | Appropriate KDF |
| Establish a commitment to data | Commitment scheme |
| Verify membership in committed data | Merkle proof or another suitable authenticated structure |
| Distribute authority over a secret | Secret sharing or threshold cryptography |
| Prove a statement without revealing its witness | Zero-knowledge proof |
| Compute over encrypted inputs | Homomorphic encryption |
| Jointly compute over private inputs | Secure multiparty computation |
| Protect data at rest | Appropriate storage-encryption architecture |
| Protect transport | Established secure-channel protocol |
| Prepare for quantum-related public-key risks | Appropriate standardized post-quantum migration strategy |

The first question is not:

"Which encryption algorithm should I use?"

The first question is:

"What security property does this system actually require?"

The answer may not involve encryption.

## XL. The Fundamental Laws of Cryptography

**First law:** Encoding is not encryption.

**Second law:** Hashing is not encryption.

**Third law:** Encryption is not authentication.

**Fourth law:** Authentication is not authorization.

**Fifth law:** A valid signature does not establish that the signed statement is true.

**Sixth law:** A public key does not establish its owner's identity without an appropriate trust mechanism.

**Seventh law:** A security parameter must be interpreted in the context of its construction.

**Eighth law:** Statistical randomness is not cryptographic unpredictability.

**Ninth law:** The clock is not a cryptographic entropy source.

**Tenth law:** A secret key should not be derived from optimism.

**Eleventh law:** A nonce is not necessarily secret, but its construction-specific requirements are not optional.

**Twelfth law:** A salt does not make a weak password strong.

**Thirteenth law:** A fast hash is not necessarily an appropriate password hash.

**Fourteenth law:** A secure primitive is not automatically a secure scheme.

**Fifteenth law:** A secure scheme is not automatically a secure protocol.

**Sixteenth law:** A secure protocol is not automatically a secure implementation.

**Seventeenth law:** A secure implementation is not automatically a secure deployment.

**Eighteenth law:** The security proof applies to its stated assumptions.

**Nineteenth law:** The threat model is part of the specification.

**Twentieth law:** The error message is part of the observable interface.

**Twenty-first law:** The compiler is part of the implementation.

**Twenty-second law:** The processor is part of the threat model.

**Twenty-third law:** The random number generator is part of the security architecture.

**Twenty-fourth law:** The key-management system is part of the security architecture.

**Twenty-fifth law:** The human operator is also part of the security architecture.

**Twenty-sixth law:** Mathematical elegance does not imply implementation simplicity.

**Twenty-seventh law:** A larger key does not compensate for an unrelated protocol defect.

**Twenty-eighth law:** Historical popularity does not establish present suitability.

**Twenty-ninth law:** Cryptographic agility is easier to design before an emergency migration.

**Thirtieth law:** A theoretical result must be interpreted under its actual model.

**Thirty-first law:** Constant-time behavior cannot be established merely by naming a function `constant_time`.

**Thirty-second law:** A variable named `secure_random` has not thereby become secure.

**Thirty-third law:** A passing test vector establishes agreement with that test vector.

**Thirty-fourth law:** A backup of encrypted data requires a viable recovery arrangement.

**Thirty-fifth law:** Cryptography cannot protect information that the application deliberately discloses.

**Thirty-sixth law:** Cryptography cannot make an inherently revealing computation result private.

**Thirty-seventh law:** The algorithm should remain secure even when its design is public, under the relevant assumptions.

**Thirty-eighth law:** Secrecy of implementation is not a substitute for cryptographic security.

**Thirty-ninth law:** The correct cryptographic library is frequently preferable to the correct-looking cryptographic implementation.

**Fortieth law:** Do not invent your own cryptographic protocol merely because the individual mathematical operations appear straightforward.

---

Humanity has developed cryptographic systems capable of establishing secrets across public communication channels.

We can prove statements without revealing their witnesses.

We can perform computations on encrypted information.

We can distribute confidential authority among mutually suspicious participants.

We can authenticate enormous collections of information using compact proofs.

We have constructed security assumptions from prime numbers, elliptic curves, high-dimensional lattices, error-correcting codes, polynomial equations, and the computational behavior of hash functions.

We have developed cryptographic systems designed to withstand computational machinery that does not yet exist at the necessary scale.

We have security reductions.

We have formal verification.

We have internationally standardized algorithms.

We have hardware security modules.

We have dedicated cryptographic processor instructions.

We have entire academic conferences devoted to determining whether particular mathematical constructions satisfy particular definitions of security.

And yet, somewhere, a software engineer is staring at a terminal.

The application uses AES-256.

The keys are generated securely.

The encryption is authenticated.

The key derivation is standardized.

The transport uses TLS 1.3.

The certificates are validated.

The implementation uses a reputable cryptographic library.

The deployment uses a dedicated key-management service.

The security audit has been completed.

The application enters production.

The engineer enables debug logging.

The application prints the plaintext.

*Secret. Established.*

*Identity. Verified.*

*Trust. Minimized.*

*Logging. Verbose.*
