- Need to implement a matrix processing library in C
- matrix.h has a header with function prototypes
- Empty matrix.c

### **1. Allocation & Initialization (6 functions)**

- `matrix_allocate` - Allocate memory for a matrix given dimensions
- `matrix_free` - Deallocate a matrix object
- `matrix_init_rand` - Fill with random integers
- `matrix_init_n` - Fill with a fixed integer n
- `matrix_init_zeros` - Fill with zeros
- `matrix_init_identity` - Create an identity matrix (1s on diagonal, 0s elsewhere)

### **2. Matrix Operations (5 functions)**

- `matrix_equal` - Check if two matrices are equal
- `matrix_sum` - Add two matrices
- `matrix_scalar_product` - Multiply matrix by a scalar
- `matrix_transposition` - Transpose a matrix
- `matrix_product` - Multiply two matrices

### **3. File I/O (2 functions)**

- `matrix_dump_file` - Save matrix to a text file
- `matrix_allocate_and_init_file` - Load matrix from a text file



#### Order tasks
Phase 1
- matrix_allocate() - done
- matrix_free - done
Phase 2
- matrix_init_zeros() - done
- matrix_int_n - done
- matrix_init_identity - done

Phase 3
- matrix_equal - done
Phase 4
- matrix_scalar_product - done
- matrix_sum - done
- matrix_transposition -> done

Phase 5
- matrix_product -> done

Phase 6
- matrix_init_rand() - done

Phase 7
- matrix_dump_file -> done
- matrix_allocate_and)init_file()