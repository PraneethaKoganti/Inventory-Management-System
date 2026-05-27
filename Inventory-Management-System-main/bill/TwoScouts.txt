A. TwoScouts

Code:

// TwoScouts TCS Codevita 13

import java.util.*;

public class TwoScouts {
    private static List<List<Integer>> g;

    private static void dfs(int u, int goal, int mask, List<Integer> res) {
        if (u == goal) {
            res.add(mask);
            return;
        }
        for (int v : g.get(u)) {
            if ((mask & (1 << (v - 1))) == 0) {
                dfs(v, goal, mask | (1 << (v - 1)), res);
            }
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();   // number of vertices
        int e = sc.nextInt();   // number of edges

        List<int[]> ed = new ArrayList<>();
        int mx = 0;
        for (int i = 0; i < e; i++) {
            int x = sc.nextInt();
            int y = sc.nextInt();
            ed.add(new int[]{x, y});
            mx = Math.max(mx, Math.max(x, y));
        }

        int s1 = sc.nextInt();
        int s2 = sc.nextInt();
        int t = sc.nextInt();
        sc.close();

        mx = Math.max(mx, Math.max(s1, Math.max(s2, t)));

        g = new ArrayList<>();
        for (int i = 0; i <= mx; i++) g.add(new ArrayList<>());

        for (int[] edge : ed) {
            g.get(edge[0]).add(edge[1]);
            g.get(edge[1]).add(edge[0]);
        }

        List<Integer> p1 = new ArrayList<>();
        List<Integer> p2 = new ArrayList<>();

        dfs(s1, t, 1 << (s1 - 1), p1);
        dfs(s2, t, 1 << (s2 - 1), p2);

        int best = Integer.MAX_VALUE;
        int tBit = 1 << (t - 1);

        for (int m1 : p1) {
            for (int m2 : p2) {
                if ((m1 & m2) == tBit) {
                    int uniq = Integer.bitCount(m1) + Integer.bitCount(m2) - 2;
                    best = Math.min(best, uniq);
                }
            }
        }

        System.out.println(best == Integer.MAX_VALUE ? "Impossible" : best);
    }
}
