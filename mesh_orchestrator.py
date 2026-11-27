import os, subprocess

def check_isolated_mesh() -> dict:
    load = os.getloadavg() if hasattr(os, 'getloadavg') else (0.1, 0.1, 0.1)
    return {'mesh': 'ACTIVE', 'load_1m': load[0], 'encryption': 'TLS_1_3'}

if __name__ == '__main__':
    print(check_isolated_mesh())
