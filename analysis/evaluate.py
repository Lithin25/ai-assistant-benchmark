import importlib.util
import json
import os

def load_module(path):
    spec = importlib.util.spec_from_file_location("mod", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def test_merge_sort(func):
    tests = [
        [3,1,2],
        [],
        [5],
        [5,4,3,2,1],
        [1,2,2,3],
    ]
    results = []
    passed = 0

    for t in tests:
        try:
            out = func(list(t))
            if out == sorted(t):
                passed += 1
            results.append({"input": t, "output": out})
        except Exception as e:
            results.append({"input": t, "error": str(e)})

    score = int((passed / len(tests)) * 50)
    return score, results


def test_sum_list(func):
    tests = [
        [1,2,3],
        [0],
        [-1,1,2],
        [10, -5, 5]
    ]
    results = []
    passed = 0

    for t in tests:
        try:
            out = func(list(t))
            if out == sum(t):
                passed += 1
            results.append({"input": t, "output": out})
        except Exception as e:
            results.append({"input": t, "error": str(e)})

    score = int((passed / len(tests)) * 50)
    return score, results


def test_iris(func):
    try:
        df = func()
        ok = (
            "species" in df.columns and
            "mean_petal_width" in df.columns and
            len(df) == 3
        )
        score = 50 if ok else 0
        return score, df.to_dict()
    except Exception as e:
        return 0, {"error": str(e)}


def evaluate():
    base = os.path.dirname(os.path.dirname(__file__))
    tasks = {
        "task1_chatgpt": ("tasks/task1_chatgpt.py", "merge_sort", test_merge_sort),
        "task1_gemini": ("tasks/task1_gemini.py", "merge_sort", test_merge_sort),
        "task2_chatgpt": ("tasks/task2_chatgpt.py", "sum_list", test_sum_list),
        "task2_gemini": ("tasks/task2_gemini.py", "sum_list", test_sum_list),
        "task3_chatgpt": ("tasks/task3_chatgpt.py", "iris_mean_petal_width", test_iris),
        "task3_gemini": ("tasks/task3_gemini.py", "iris_mean_petal_width", test_iris),
    }

    final = {}

    for name, (path, func_name, tester) in tasks.items():
        full_path = os.path.join(base, path)

        if not os.path.exists(full_path):
            final[name] = {"error": "file not found"}
            continue

        try:
            mod = load_module(full_path)
            func = getattr(mod, func_name)
            score, results = tester(func)
            final[name] = {
                "score": score,
                "results": results
            }
        except Exception as e:
            final[name] = {"error": str(e)}

    os.makedirs(os.path.join(base, "results"), exist_ok=True)

    with open(os.path.join(base, "results", "results.json"), "w") as f:
        json.dump(final, f, indent=2)

    print("Evaluation complete. Check results/results.json")

if __name__ == "__main__":
    evaluate()
