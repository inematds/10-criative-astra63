#if defined(__CUDA_ARCH__) && __CUDA_ARCH__ >= 1200
#undef __CUDA_ARCH__
#define __CUDA_ARCH__ 860
#endif
