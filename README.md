## Reed-Solomon Prototype

This is a simplified non-systematic implementation
demonstrating the mathematical foundations of 
Reed-Solomon error correction using Lagrange 
interpolation over GF(257).

Limitations:
- Handles missing shards only (erasure)
- Cannot detect or correct corrupted data
- Not suitable for production use
- Educational/demonstration purposes only

Key concepts demonstrated:
- Polynomial evaluation
- Lagrange interpolation
- Modular arithmetic over prime field
