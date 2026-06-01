def process_course_requests(course_catalog: dict, student_requests: list):
    accepted = []
    rejections = []
    for course in student_requests:
        if course not in course_catalog:
            rejections.append(f"Rejected {course}: course not found in catalog")
            continue
        s_new, e_new = course_catalog[course]
        conflict_found = False
        for ex_course in accepted:
            s_ex, e_ex = course_catalog[ex_course]
            if (s_new < e_ex) and (s_ex < e_new):
                rejections.append(f"Rejected {course}: conflicts with {ex_course} ({s_ex}-{e_ex})")
                conflict_found = True
                break
        if not conflict_found:
            accepted.append(course)
    return accepted, rejections

# Example run
catalog = {'CS101': (900, 1100), 'MATH200': (1000, 1200), 'PHYS101': (1300, 1500), 'ART101': (1030, 1130)}
requests = ['CS101', 'MATH200', 'PHYS101', 'ART101']
acc, rej = process_course_requests(catalog, requests)
print("Accepted:", acc)
for r in rej:
    print(r)
# Example run #2
catalog = {'LIT200': (1300, 1600), 'HIST300': (1400, 1500)}
requests = ['LIT200', 'HIST300']
acc, rej = process_course_requests(catalog, requests)
print("Accepted:", acc)
for r in rej:
    print(r)
# Example run #3
catalog = {'MATH101': (800, 930), 'PHYS101': (930, 1100)}
requests = ['MATH101', 'PHYS101']
acc, rej = process_course_requests(catalog, requests)
print("Accepted:", acc)
for r in rej:
    print(r)