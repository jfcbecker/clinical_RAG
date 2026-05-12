import yaml

_config = None

def load_config(path='config.yaml'):
    global _config
    if _config is None:
        with open(path, 'r') as f:
            _config = yaml.safe_load(f)
    return _config

def cfg(key, default=None):
    conf = load_config()
    for part in key.split('.'):
        if not isinstance(conf, dict) or part not in conf:
            return default
        conf = conf[part]
    return conf