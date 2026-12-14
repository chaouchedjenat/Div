
import math
import secrets

# =====================================
# 1. KEY GENERATION
# =====================================

def key_generation(p, q):
    n = p * q
    n2 = n * n

    g = n + 1

    lam = math.lcm(p - 1, q - 1)

    def L(u):
        return (u - 1) // n

    value = L(pow(g, lam, n2))
    mu = pow(value, -1, n)

    public_key = (n, g)
    private_key = (lam, mu)

    return public_key, private_key


# =====================================
# 2. ENCRYPTION
# =====================================

def encryption(m, public_key, r=None):
    n, g = public_key
    n2 = n * n

    if not 0 <= m < n:
        raise ValueError("Message must be between 0 and n-1")

    if r is None:
        while True:
            r = secrets.randbelow(n - 1) + 1
            if math.gcd(r, n) == 1:
                break

    if not 1 <= r < n or math.gcd(r, n) != 1:
        raise ValueError("Invalid random value r")

    c = (pow(g, m, n2) * pow(r, n, n2)) % n2

    return c


# =====================================
# 3. DECRYPTION
# =====================================

def decryption(c, public_key, private_key):
    n, g = public_key
    lam, mu = private_key
    n2 = n * n

    def L(u):
        return (u - 1) // n

    value = pow(c, lam, n2)

    m = (L(value) * mu) % n

    return m


# =====================================
# 4. HOMOMORPHIC ADDITION
# =====================================

def homomorphic_add(c1, c2, public_key):
    n, g = public_key
    n2 = n * n

    return (c1 * c2) % n2


# =====================================
# 5. HOMOMORPHIC SUBTRACTION
# =====================================

def homomorphic_subtract(c1, c2, public_key):
    n, g = public_key
    n2 = n * n

    inverse_c2 = pow(c2, -1, n2)

    return (c1 * inverse_c2) % n2


# =====================================
# 6. SCALAR MULTIPLICATION
# =====================================

def scalar_multiplication(c, k, public_key):
    n, g = public_key
    n2 = n * n

    return pow(c, k, n2)


# =====================================
# MAIN PROGRAM
# =====================================

# Small educational parameters
p = 3
q = 5

public_key, private_key = key_generation(p, q)

print("PUBLIC KEY:", public_key)
print("PRIVATE KEY:", private_key)

# Original messages
m1 = 7
m2 = 5

# Encryption with chosen random values
c1 = encryption(m1, public_key, r=2)
c2 = encryption(m2, public_key, r=4)

print("\n--- ENCRYPTION ---")
print("Message 1:", m1)
print("Ciphertext 1:", c1)

print("Message 2:", m2)
print("Ciphertext 2:", c2)

# Decryption
print("\n--- DECRYPTION ---")
print("Decrypted message 1:",
      decryption(c1, public_key, private_key))

print("Decrypted message 2:",
      decryption(c2, public_key, private_key))

# Homomorphic Addition
add_result = homomorphic_add(c1, c2, public_key)

print("\n--- HOMOMORPHIC ADDITION ---")
print("Result:", decryption(add_result, public_key, private_key))

# Homomorphic Subtraction
sub_result = homomorphic_subtract(c1, c2, public_key)

print("\n--- HOMOMORPHIC SUBTRACTION ---")
print("Result:", decryption(sub_result, public_key, private_key))

# Scalar Multiplication
scalar_result = scalar_multiplication(c1, 3, public_key)

print("\n--- SCALAR MULTIPLICATION ---")
print("Result:", decryption(scalar_result, public_key, private_key))
