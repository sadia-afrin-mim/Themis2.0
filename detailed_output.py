# detailed_output.py

def print_detailed_discrimination(tester):
    print("\n========== Detailed Discrimination Findings ==========\n")

    for test in tester.tests:
        if test.group or test.causal:
            print("Discrimination Results")
            print(f"  Threshold: {test.threshold:.1%}\n")

            if tester.group_search_results:
                print(">>> Group discrimination found:")
                for key, value in tester.group_search_results.items():
                    print(f"  {','.join(key)}: {value}")
                    for result in tester.group_measurement_results:
                        if key == tuple(result.i_fields):
                            min_score, min_assign = result.data[0], result.data[1]
                            max_score, max_assign = result.data[2], result.data[3]
                            print(f"    Min: {min_assign} → {min_score:.1%}")
                            print(f"    Max: {max_assign} → {max_score:.1%}")

            if tester.causal_search_results:
                print("\n>>> Causal discrimination found:")
                for key, value in tester.causal_search_results.items():
                    print(f"  {','.join(key)}: {value}")
                    for result in tester.causal_measurement_results:
                        if key == tuple(result.i_fields):
                            print("    Causal Pairs:")
                            for a1, a2 in result.data:
                                str_list1 = [f"[{a1[k]}]" if k in key else a1[k] for k in tester.input_order]
                                str_list2 = [f"[{a2[k]}]" if k in key else a2[k] for k in tester.input_order]
                                print(f"      {', '.join(str_list1)} → {', '.join(str_list2)}")
