

def returnable(success, output, returncode, error):
    return {
        "success": success ,
        "output": output,
        "error": error,
        "returncode": returncode
    }