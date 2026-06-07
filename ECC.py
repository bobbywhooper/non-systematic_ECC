# =====================================================================
# BLOCK 1: POLYNOMIAL & CRYPTO UTILITIES
# =====================================================================

def solve_polynomial(x, coefficients, prime):
    """Evaluates a polynomial at position x using Horner's Method."""
    result = 0
    # Evaluate from the highest exponent down to the constant
    for coef in reversed(coefficients):
        result = (result * x + coef) % prime
    return result

def poly_mul(poly1, poly2, prime):
    """Multiplies two polynomials together under a prime modulo sandbox."""
    new_size = len(poly1) + len(poly2) - 1 # The same logic as threshold (Index determines exponent/power)
    result = [0] * new_size 
    
    for i in range(len(poly1)):
        for j in range(len(poly2)):
            result[i + j] = (result[i + j] + poly1[i] * poly2[j]) % prime
            
            
    return result

def scale_poly(polynomial, factor, prime):
    """Scales an entire polynomial list by a single multiplier factor."""
    scaled = [0] * len(polynomial)
    for idx, coefficient in enumerate(polynomial):
        scaled[idx] = (coefficient * factor) % prime
    return scaled

# =====================================================================
# BLOCK 2: REED-SOLOMON ENCODER
# =====================================================================

def encode_rs(message_bytes, total_shards, prime):
    """Generates coordinate shards from raw data bytes."""
    encoded_package = []

    for shard_id in range(1, total_shards + 1):
        # Shard ID acts as our 'x' coordinate
        parity_value = solve_polynomial(shard_id, message_bytes, prime)
        encoded_package.append((shard_id, parity_value))

    return encoded_package

# =====================================================================
# BLOCK 3: REED-SOLOMON DECODER
# =====================================================================

def decode_rs(encoded_package, prime):
    """Reconstructs the original coefficients using Lagrange Interpolation."""
    expanded_polynomial = [0] * len(encoded_package)
    
    for i, (xi, yi) in enumerate(encoded_package):
        denominator = 1
        numerator = [1]
        
        for j, (xj, yj) in enumerate(encoded_package):
            if i != j:
                denominator *= (xi - xj)
                bracket = [-xj, 1]
                numerator = poly_mul(numerator, bracket, prime)
        
        # Calculate the scaling factor for this channel
        denom_inverse = pow(denominator, -1, prime)
        scale_factor = (yi * denom_inverse) % prime
        
        # Scale our current player's equation
        original_coefficient = scale_poly(numerator, scale_factor, prime)
        
        # Merge this channel's values directly into our master scoreboard
        for power, coef in enumerate(original_coefficient):
            expanded_polynomial[power] = (expanded_polynomial[power] + coef) % prime
            
    return expanded_polynomial


# Use 257 as our prime sandbox so the modular math works perfectly
PRIME_SANDBOX = 257  

# 1. Your original "Hi" data bytes
message = [72, 73]  

# 2. Encode into 3 shards
encoded_shards = encode_rs(message, total_shards=len(message), prime=PRIME_SANDBOX)
print("Generated Shards:", encoded_shards)

# 3. Decode using ALL 3 shards
decoded_message = decode_rs(encoded_shards, prime=PRIME_SANDBOX)
print("Decoded Output   :", decoded_message)

# Simulate losing Shard 2 entirely over the network
damaged_shards = [encoded_shards[0], encoded_shards[2]] # Only contains Shard 1 and Shard 3
print("Damaged Network Package:", damaged_shards)

# Try decoding with missing data
recovered_message = decode_rs(damaged_shards, prime=PRIME_SANDBOX)
print("Recovered Output       :", recovered_message)

    # Assuming decoded_message is [72, 73, 0]
# 1. Clean up the trailing zeros
while decoded_message and decoded_message[-1] == 0:
    decoded_message.pop()

# 2. Convert the integer list to raw bytes
reconstructed_bytes = bytes(decoded_message)

# 3. Save the bytes back to a physical file
output_filename = "ECC.txt"
with open(output_filename, "wb") as f:
    f.write(reconstructed_bytes)

print(f"Success! File reconstructed and saved to '{output_filename}'")
