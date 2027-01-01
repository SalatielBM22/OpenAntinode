# SPDX-License-Identifier: GPL-3.0-or-later
cmake_minimum_required(VERSION 3.28)
project(openantinode LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

set(OA_SANITIZE "" CACHE STRING "Comma-separated sanitizers, e.g. address,undefined or thread")

# Targets of this project link oa_options; third-party targets do not.
add_library(oa_options INTERFACE)
target_compile_options(oa_options INTERFACE
  -Wall -Wextra -Wpedantic -Wconversion -Wsign-conversion -Wshadow -Werror)
target_compile_definitions(oa_options INTERFACE _GLIBCXX_ASSERTIONS)
if(OA_SANITIZE)
  target_compile_options(oa_options INTERFACE
    -fsanitize=${OA_SANITIZE} -fno-sanitize-recover=all -fno-omit-frame-pointer)
  target_link_options(oa_options INTERFACE -fsanitize=${OA_SANITIZE})
endif()

enable_testing()
find_package(Python3 3.11 REQUIRED COMPONENTS Interpreter)
add_test(NAME spec_contracts
  COMMAND ${Python3_EXECUTABLE} ${CMAKE_CURRENT_SOURCE_DIR}/spec/check.py)
