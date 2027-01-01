# SPDX-License-Identifier: GPL-3.0-or-later
cmake_minimum_required(VERSION 3.28)
project(openantinode LANGUAGES CXX)

if(NOT CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  message(FATAL_ERROR "OpenAntinode builds with Clang/LLVM only (ADR-0002), not ${CMAKE_CXX_COMPILER_ID}.")
endif()

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

# Global rather than on oa_options: third-party C++ built here must share the ABI.
add_compile_options(-stdlib=libc++)
add_link_options(-stdlib=libc++)

include(CheckCXXSourceCompiles)
unset(OA_HAS_LIBCXX CACHE) # a cached failure would survive installing libc++
set(CMAKE_REQUIRED_FLAGS -stdlib=libc++)
set(CMAKE_REQUIRED_LINK_OPTIONS -stdlib=libc++)
check_cxx_source_compiles("#include <expected>
int main() { std::expected<int, int> e{0}; return e.value(); }" OA_HAS_LIBCXX)
if(NOT OA_HAS_LIBCXX)
  message(FATAL_ERROR "libc++ with std::expected is required (libc++-20-dev and libc++abi-20-dev).")
endif()
unset(CMAKE_REQUIRED_FLAGS)
unset(CMAKE_REQUIRED_LINK_OPTIONS)

set(OA_SANITIZE "" CACHE STRING "Comma-separated sanitizers, e.g. address,undefined or thread")

# Targets of this project link oa_options; third-party targets do not.
add_library(oa_options INTERFACE)
target_compile_options(oa_options INTERFACE
  -Wall -Wextra -Wpedantic -Wconversion -Wsign-conversion -Wshadow -Werror)
target_compile_definitions(oa_options INTERFACE _LIBCPP_HARDENING_MODE=_LIBCPP_HARDENING_MODE_EXTENSIVE)
if(OA_SANITIZE)
  target_compile_options(oa_options INTERFACE
    -fsanitize=${OA_SANITIZE} -fno-sanitize-recover=all -fno-omit-frame-pointer)
  target_link_options(oa_options INTERFACE -fsanitize=${OA_SANITIZE})
endif()

enable_testing()
find_package(Python3 3.11 REQUIRED COMPONENTS Interpreter)
add_test(NAME spec_contracts
  COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/spec/check.py)
