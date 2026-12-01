"""Load Real-ESRGAN realesr-general-x4v3 (SRVGGNetCompact) weights without torch and export an ONNX graph."""
import zipfile, pickle, numpy as np, onnx
from onnx import helper, TensorProto, numpy_helper

z = zipfile.ZipFile("/home/claude/sr/realesr-general-x4v3.pth")
root = z.namelist()[0].split("/")[0]

class Storage:
    def __init__(self, key, dtype): self.key, self.dtype = key, dtype

def rebuild_tensor(storage, offset, size, stride, *a):
    buf = np.frombuffer(z.read(f"{root}/data/{storage.key}"), dtype=storage.dtype)
    n = int(np.prod(size)) if size else 1
    return np.lib.stride_tricks.as_strided(buf[offset:], shape=size, strides=[s * buf.itemsize for s in stride]).copy() if size else buf[offset:offset + 1].copy()

class U(pickle.Unpickler):
    def find_class(self, mod, name):
        if name == "_rebuild_tensor_v2": return rebuild_tensor
        if name in ("FloatStorage",): return np.float32
        if mod == "collections" and name == "OrderedDict":
            import collections; return collections.OrderedDict
        if name == "_rebuild_parameter": return lambda d, *a: d
        return super().find_class(mod, name)
    def persistent_load(self, pid):
        _, cls, key, loc, n = pid
        return Storage(key, np.float32)

sd = U(z.open(f"{root}/data.pkl")).load()
if "params" in sd: sd = sd["params"]
keys = list(sd.keys()); print(len(keys), keys[:4], keys[-3:])

nodes, inits = [], []
def init(name, arr): inits.append(numpy_helper.from_array(arr.astype(np.float32), name)); return name
x = "input"; cur = x; i = 0
body = sorted({int(k.split(".")[1]) for k in keys})
for idx in body:
    w = sd.get(f"body.{idx}.weight"); b = sd.get(f"body.{idx}.bias")
    if w is not None and w.ndim == 4:
        out = f"c{idx}"
        nodes.append(helper.make_node("Conv", [cur, init(f"w{idx}", w), init(f"b{idx}", b)], [out], pads=[1, 1, 1, 1], kernel_shape=[3, 3]))
        cur = out
    elif w is not None:  # PReLU weight
        out = f"p{idx}"
        nodes.append(helper.make_node("PRelu", [cur, init(f"a{idx}", w.reshape(-1, 1, 1))], [out])); cur = out
# pixel shuffle x4
nodes.append(helper.make_node("DepthToSpace", [cur], ["ps"], blocksize=4, mode="CRD"))
nodes.append(helper.make_node("Resize", [x, "", init("scales", np.array([1, 1, 4, 4], np.float32))], ["up"], mode="nearest"))
nodes.append(helper.make_node("Add", ["ps", "up"], ["output"]))
g = helper.make_graph(nodes, "srvgg", [helper.make_tensor_value_info("input", TensorProto.FLOAT, [1, 3, None, None])],
                      [helper.make_tensor_value_info("output", TensorProto.FLOAT, [1, 3, None, None])], inits)
m = helper.make_model(g, opset_imports=[helper.make_opsetid("", 13)]); m.ir_version = 8
onnx.checker.check_model(m); onnx.save(m, "/home/claude/sr/realesr.onnx"); print("saved")
