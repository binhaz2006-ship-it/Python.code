from geopy.geocoders import Nominatim
import openrouteservice
import random
geolocator = Nominatim(user_agent="PickupOptimizer", timeout=10)

addresses = {
    "Driver": "Hồ Gươm, Hà Nội",
    "A": "Đại học Bách Khoa Hà Nội",
    "B": "Đại học Quốc gia Hà Nội",
    "C": "Vinhomes Ocean Park, Hà Nội"
}

coords = {}
for name, addr in addresses.items():
    location = geolocator.geocode(addr)
    if location is None:
        print(f" th nay ko có {addr}") 
        continue
    coords[name] = (location.longitude, location.latitude)
client = openrouteservice.Client(
    key="eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjBjZjA3ZDVmNDI4ZTRlMmM4NjNkNGIyNGUwNjhhMmZiIiwiaCI6Im11cm11cjY0In0="
)
locations= []
order_points = ["Driver", "A","B","C"]
for name in addresses.keys():
    locations.append(coords[name])
matrix = client.distance_matrix(
    locations=locations,
    profile='driving-car',
    metrics=['distance','duration'],
    units='km',
)

dist_matrix = {}
for i, p1 in enumerate(order_points):
    for j, p2 in enumerate(order_points):
        if i != j:
            dist_matrix[(p1, p2)] = matrix['distances'][i][j]

print("✔️ Ma trận khoảng cách đã tạo xong (1 request duy nhất)\n")

def route_distance(order):
    total = 0
    start = order[0]
    for i in range(1, len(order)):
        total += dist_matrix[(start, order[i])]
        start = order[i]
    return total

def init_population(pop_size):
    base = ["A", "B", "C"]
    return [random.sample(base, len(base)) for _ in range(pop_size)]

def crossover(p1, p2):
    a, b = sorted(random.sample(range(len(p1)), 2))
    child = [-1] * len(p1)
    child[a:b+1] = p1[a:b+1]
    fill = [x for x in p2 if x not in child]
    j = 0
    for i in range(len(child)):
        if child[i] == -1:
            child[i] = fill[j]
            j += 1
    return child

def mutate(order, rate=0.2):
    order = order[:]
    for i in range(len(order)):
        if random.random() < rate:
            j = random.randrange(len(order))
            order[i], order[j] = order[j], order[i]
    return order

def GA(pop_size=40, gens=80, crossover_rate=0.9, mutation_rate=0.2):
    pop = init_population(pop_size)
    best = min(pop, key=lambda o: route_distance(["Driver"] + o))
    best_dist = route_distance(["Driver"] + best)

    for _ in range(gens):
        new_pop = []
        pop.sort(key=lambda o: route_distance(["Driver"] + o))
        new_pop.extend(pop[:2])

        while len(new_pop) < pop_size:
            p1, p2 = random.sample(pop, 2)
            if random.random() < crossover_rate:
                child = crossover(p1, p2)
            else:
                child = p1[:]
            child = mutate(child, mutation_rate)
            new_pop.append(child)

        pop = new_pop

        cur_best = min(pop, key=lambda o: route_distance(["Driver"] + o))
        cur_best_dist = route_distance(["Driver"] + cur_best)

        if cur_best_dist < best_dist:
            best, best_dist = cur_best, cur_best_dist

    return best, best_dist

# ============================
# 5) Chạy GA
# ============================
best_order, best_distance = GA()

print("🚗 Lộ trình tối ưu:", ["Driver"] + best_order)
print(f"📏 Quãng đường ngắn nhất: {best_distance:.2f} km")
print(matrix['durations'])
# ============================
#  TẠO TIME MATRIX
# ============================

time_matrix = {}
for i, p1 in enumerate(order_points):
    for j, p2 in enumerate(order_points):
        if i != j:
            time_matrix[(p1, p2)] = matrix['durations'][i][j]

# Hàm tính tổng thời gian theo lộ trình
def route_time(order):
    total_time = 0
    start = order[0]
    for i in range(1, len(order)):
        total_time += time_matrix[(start, order[i])]
        start = order[i]
    return total_time

# In thời gian của lộ trình tối ưu
best_time = route_time(["Driver"] + best_order)
print(f"⏱️ Thời gian dự kiến: {best_time/60:.2f} phút")
