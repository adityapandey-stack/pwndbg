"""Architecture utility helpers for architecture-agnostic testing.

This module provides utilities to help with running architecture-agnostic tests
from pwndbg, addressing issue #3495.
"""

import platform
import struct


def get_architecture():
    """Get the current system architecture.
    
    Returns:
        str: The architecture name ('x86_64', 'aarch64', 'i386', etc.)
    """
    return platform.machine()


def is_64bit():
    """Check if the system is 64-bit.
    
    Returns:
        bool: True if 64-bit architecture, False otherwise
    """
    return struct.calcsize('P') == 8


def is_x86_64():
    """Check if the current architecture is x86_64.
    
    Returns:
        bool: True if x86_64, False otherwise
    """
    arch = get_architecture()
    return arch in ('x86_64', 'AMD64')


def is_aarch64():
    """Check if the current architecture is ARM64/aarch64.
    
    Returns:
        bool: True if aarch64, False otherwise
    """
    arch = get_architecture()
    return arch in ('aarch64', 'arm64')


def get_register_names(architecture=None):
    """Get common register names for the given architecture.
    
    Args:
        architecture (str, optional): Architecture name. If None, uses current system.
        
    Returns:
        dict: Mapping of register names to their indices/sizes
    """
    if architecture is None:
        architecture = get_architecture()
    
    register_map = {
        'x86_64': {
            'rax': 0, 'rbx': 1, 'rcx': 2, 'rdx': 3,
            'rsi': 4, 'rdi': 5, 'rbp': 6, 'rsp': 7,
            'eax': 0, 'ebx': 1, 'ecx': 2, 'edx': 3,
        },
        'aarch64': {
            'x0': 0, 'x1': 1, 'x2': 2, 'x3': 3,
            'x4': 4, 'x5': 5, 'x6': 6, 'x7': 7,
            'sp': 31, 'lr': 30, 'fp': 29,
        },
    }
    
    return register_map.get(architecture, {})
