package com.codevibers.ecoquest.view;

import java.util.ArrayList;
import java.util.List;
import java.util.Set;

import com.codevibers.ecoquest.model.TileMap;
import com.codevibers.ecoquest.model.TileMap.Tile;

import javafx.scene.Group;
import javafx.scene.image.Image;
import javafx.scene.image.ImageView;

/**
 * Static tile art for one scene (grass, road, river, bridges) plus a backdrop strip for rows 0-2.
 */
public final class MapView {
    private static final int PX = Sprites.PX;
    /** Scenes whose road and river tiles come in edge variants (kerb or bank on the outer rows). */
    private static final Set<String> EDGED = Set.of("house", "park", "river", "ind", "market", "beach", "dump", "arctic", "jungle", "city");

    private final TileMap map;
    private final Group root = new Group();
    private final List<ImageView> water = new ArrayList<>();
    private final List<Integer> waterRows = new ArrayList<>();
    private final ImageView boat = Sprites.view("world/boat.png");
    private final String scene;
    /** The river and city levels draw their own copy of the grass and road (and the city its backdrop); the boss and story scenes keep the original art. */
    private final String pre;
    private double t;
    private int frame;

    public MapView(TileMap map, String scene) { this(map, scene, null); }

    /** `boatImage` is the moored boat in the equipped hull paint (null = the plain wooden one). */
    public MapView(TileMap map, String scene, Image boatImage) {
        this.map = map;
        if (boatImage != null) boat.setImage(boatImage);
        this.scene = scene;
        this.pre = ("river".equals(scene) || "city".equals(scene)) ? "play_" : "";
        root.getChildren().add(Sprites.view("backdrop/" + ("city".equals(scene) ? "play_" : "") + scene + ".png"));
        for (int c = 0; c < TileMap.COLS; c++) {
            for (int r = 3; r < TileMap.ROWS; r++) {
                ImageView v;
                Tile tile = map.at(c, r);
                switch (tile) {
                    case ROAD -> v = Sprites.view("tiles/" + pre + "road_" + scene + edge(r, TileMap.ROAD_TOP, TileMap.ROAD_BOTTOM) + ".png");
                    case WATER -> {
                        v = Sprites.view("tiles/water_" + waterScene() + edge(r, TileMap.RIVER_TOP, TileMap.RIVER_BOTTOM) + "_0.png");
                        water.add(v);
                        waterRows.add(r);
                    }
                    case BRIDGE -> v = Sprites.view("tiles/bridge_" + scene + ".png");
                    default -> v = Sprites.view("tiles/" + pre + "ground_" + scene + "_" + (((c * 7 + r * 13) % 5 == 0) ? "b" : "a") + ".png");
                }
                v.setLayoutX(c * PX);
                v.setLayoutY(r * PX);
                root.getChildren().add(v);
            }
        }
        root.getChildren().add(boat);
        update(0);
    }

    /** The park has no bank-edge water tiles of its own (Zen Garden's river), so it borrows the river's. */
    private String waterScene() { return "park".equals(scene) ? "river" : scene; }

    private String edge(int row, int top, int bottom) {
        if (!EDGED.contains(scene)) return "";
        return row == top ? "_top" : row == bottom ? "_bot" : "";
    }

    public Group root() { return root; }

    public void update(double tpf) {
        t += tpf;
        int f = (int) (t * 2) % 2;
        if (f != frame || t == 0) {
            frame = f;
            for (int i = 0; i < water.size(); i++) {
                String e = edge(waterRows.get(i), TileMap.RIVER_TOP, TileMap.RIVER_BOTTOM);
                water.get(i).setImage(Sprites.get("tiles/water_" + waterScene() + e + "_" + f + ".png"));
            }
        }
        boat.setVisible(map.river() && !map.boatBoarded);
        boat.setLayoutX(map.boatCol * PX);
        boat.setLayoutY(map.boatRow * PX + Math.round(Math.sin(t * 2.5) * 2));
    }
}
