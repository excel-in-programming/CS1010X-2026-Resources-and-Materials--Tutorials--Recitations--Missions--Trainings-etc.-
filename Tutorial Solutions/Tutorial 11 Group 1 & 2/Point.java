public class Point {
    private int x;
    private int y;
    
    public Point(int x, int y) {
        this.x = x;
        this.y = y;
    }

    public int squaredDistanceTo(Point other) {
        int dx = this.x - other.x;
        int dy = this.y - other.y;
        return dx*dx + dy*dy;
    }

    @Override
    public boolean equals(Object obj) {
        if (this == obj) {
            return true;
        }
        if (!(obj instanceof Point)) {
            return false;
        }
        Point other = (Point) obj;
        return this.x == other.x && this.y == other.y;
    }

    @Override
    public String toString() {
        return "(" + x + ", " + y + ")";
    }

    public static void main(String[] args) {
        Point p = new Point(0, 0);
        System.out.println(p); // (0, 0)
        Point q = new Point(3, 4);
        System.out.println(p.squaredDistanceTo(q)); // 25
        Point r = new Point(0, 0);
        System.out.println(p.equals(r)); // true
    }
}
