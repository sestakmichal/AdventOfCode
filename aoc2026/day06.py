from lib import BidirectionalGraph, Grid, Point
import math, heapq, time

class Day6Graph(BidirectionalGraph):
    def create_grid(self) -> None:
        # square root the interval which is 1..9 for test or 1..2026 for real input aka. it is square grid
        size = math.floor(math.sqrt(self.find_min_max_nodes()[1]))
        self.grid = Grid.create(size, size, None)

    def find_corner(self) -> int:
        for node in self.adj:
            connected_nodes = self.adj[node]
            if len(connected_nodes) == 2:
                return node

        return None

    def get_existing_neighbours(self, p: Point) -> set[int]:
        neighbours_around: set[int] = set()
        for np in self.grid.valid_neighbors4(p):
            n_val = self.grid.get(np, -1)
            if n_val != None and n_val > -1:
                neighbours_around.add(n_val)

        return neighbours_around
    
    def construct_grid(self) -> None:
        # so it does not go row by row and get stuck
        def ring_key(p: Point) -> tuple[int, int, int, int]:
            # Ring (square layer around (0, 0)), radial tie-breaker, then (x, y)
            return (max(p.row, p.col), p.row * p.row + p.col * p.col, p.row, p.col)
        
        start_node = self.find_corner()
        start_p = Point(0, 0)
        start_prio = len(self.grid.valid_neighbors4(Point(0, 0)))
        r0, rad0, x0, y0 = ring_key(start_p)
        
        seen: set[int] = {start_node}
        queued: set[Point] = {start_p}

        self.grid.set(start_p, start_node)
        # negated priority as priority queue goes for the lowest nubmer. highest is needed in this case.
        pq: list[tuple[int, int, int, int, int, Point]] = [(-start_prio, r0, rad0, x0, y0, start_p)]

        while pq:
            _, _, _, _, _, p = heapq.heappop(pq)

            # get possible values that can land in the spot - seen values
            existing = self.get_existing_neighbours(p)
            candidates = set()
            if existing:
                candidates = set.intersection(*(self.get_neighbors(n) for n in existing)) - seen

            if candidates:
                val = candidates.pop()
                self.grid.set(p, val)
                seen.add(val)

            # spread further
            for spread_neighbour in self.grid.valid_neighbors4(p):
                if spread_neighbour not in queued and self.grid.get(spread_neighbour) is None: # not yet visited
                    queued.add(spread_neighbour)

                    prio = len(self.get_existing_neighbours(spread_neighbour))
                    ring, radial, nx, ny = ring_key(spread_neighbour)
                    heapq.heappush(pq, (-prio, ring, radial, nx, ny, spread_neighbour))

            print()
            print(self.grid)
            time.sleep(0.03)

            if p.row == p.col == self.grid.height // 2:
                break

    def get_center_val(self) -> int:
        w = self.grid.width // 2
        h = self.grid.height // 2

        return self.grid.get(Point(w, h), -1)

def parse_input(raw: str):
    graph = Day6Graph()
    
    for line in [line.strip() for line in raw.splitlines() if line.strip()]:
        light, connected = line.split("-")
        for v in connected.split(","):
            graph.add_edge(int(light), int(v))

    return graph

def part1(data: Day6Graph) -> int:
    data.create_grid()
    data.construct_grid()
    return data.get_center_val()


def part2(data: Day6Graph) -> int:
    # TODO: Implement 2026 Day 6 Part 2
    return None
