package com.codevibers.ecoquest.view;

import java.util.ArrayList;
import java.util.List;
import java.util.Random;

import com.codevibers.ecoquest.EcoQuestApp;
import com.codevibers.ecoquest.model.BinType;
import com.codevibers.ecoquest.model.Direction;
import com.codevibers.ecoquest.model.Sfx;

import javafx.geometry.Rectangle2D;
import javafx.scene.image.ImageView;
import javafx.scene.paint.Color;
import javafx.scene.paint.CycleMethod;
import javafx.scene.paint.LinearGradient;
import javafx.scene.paint.RadialGradient;
import javafx.scene.paint.Stop;
import javafx.scene.shape.Circle;
import javafx.scene.shape.Rectangle;
import javafx.scene.transform.Shear;

/**
 * Title screen: a sunlit meadow (backdrop/title_bg.png) with a low sun, drifting clouds, three bands of grass
 * that sway in a travelling wind wave, soft wind streaks and tumbling petals, the five bins bobbing in the
 * grass, and the start menu. Wind comes in gusts on top of a gentle breeze; everything keys off {@link #wind}.
 */
public final class MainMenuScreen extends Screen {
    // ---- swaying grass: 3 depth bands, each cut into vertical strips so the sway can ripple across the screen
    private static final int BANDS = 3;
    private static final int STRIPS = 8;
    private static final double STRIP_W = Ui.W / (double) STRIPS;
    private static final double[] PIVOT = {372, 420, 462};     // y where each band's blades are rooted
    private static final double[] SWAY = {0.030, 0.045, 0.060};

    // ---- clouds: art positions (px) and drift speeds (px/s)
    private static final double[][] CLOUD_POS = {{42, 48}, {276, 120}, {450, 30}, {174, 186}, {528, 156}, {594, 90}};
    private static final double[] CLOUD_SPEED = {8, 5, 10, 6, 7, 4};

    private static final int STREAKS = 14;
    private static final int PETALS = 22;
    private static final Color[] PETAL_COLORS = {
        Color.web("#ffffff"), Color.web("#ffd6e8"), Color.web("#fff3a8"), Color.web("#d6c8ff"), Color.web("#c8f0a0")};

    private final Random rnd = new Random();
    private final MenuBox menu;
    private final ImageView[] bins = new ImageView[5];
    private final Ui.Label wallet;

    private final ImageView[] clouds = new ImageView[CLOUD_POS.length];
    private final double[] cloudX = new double[CLOUD_POS.length];
    private final Shear[][] shears = new Shear[BANDS][STRIPS];
    private final Circle sunGlow;

    private final Rectangle[] streak = new Rectangle[STREAKS];
    private final double[] streakY = new double[STREAKS];
    private final double[] streakV = new double[STREAKS];
    private final double[] streakAge = new double[STREAKS];
    private final double[] streakLife = new double[STREAKS];
    private final double[] streakPhase = new double[STREAKS];

    private final Rectangle[] petal = new Rectangle[PETALS];
    private final double[] petalX = new double[PETALS];
    private final double[] petalY = new double[PETALS];
    private final double[] petalSpeed = new double[PETALS];
    private final double[] petalPhase = new double[PETALS];

    private double t;
    private double swayPhase;
    private double wind = 0.4;
    private double gustT = -1;
    private double gustLen = 4;
    private double nextGust = 2.0;

    public MainMenuScreen(EcoQuestApp app) {
        super(app);
        root.getChildren().add(Sprites.view("backdrop/title_bg.png"));

        // low sun: soft warm glow over the horizon (the sun disc itself is painted into the backdrop)
        sunGlow = new Circle(612, 297, 95);
        sunGlow.setFill(new RadialGradient(0, 0, 0.5, 0.5, 0.5, true, CycleMethod.NO_CYCLE,
                new Stop(0.0, Color.web("#fff0b0", 0.50)),
                new Stop(0.45, Color.web("#ffe08a", 0.20)),
                new Stop(1.0, Color.web("#ffe08a", 0.0))));
        root.getChildren().add(sunGlow);

        for (int i = 0; i < clouds.length; i++) {
            clouds[i] = Sprites.view("backdrop/cloud_" + i + ".png");
            cloudX[i] = CLOUD_POS[i][0];
            clouds[i].setLayoutX(cloudX[i]);
            clouds[i].setLayoutY(CLOUD_POS[i][1]);
            root.getChildren().add(clouds[i]);
        }

        for (int b = 0; b < BANDS; b++) {
            for (int i = 0; i < STRIPS; i++) {
                ImageView strip = Sprites.view("backdrop/title_grass" + b + ".png");
                strip.setViewport(new Rectangle2D(i * STRIP_W, 0, STRIP_W, Ui.H));
                strip.setLayoutX(i * STRIP_W);
                shears[b][i] = new Shear(0, 0, 0, PIVOT[b]);
                strip.getTransforms().add(shears[b][i]);
                root.getChildren().add(strip);
            }
        }

        LinearGradient streakFill = new LinearGradient(0, 0, 1, 0, true, CycleMethod.NO_CYCLE,
                new Stop(0, Color.web("#ffffff", 0)), new Stop(0.5, Color.web("#ffffff", 0.9)), new Stop(1, Color.web("#ffffff", 0)));
        for (int i = 0; i < STREAKS; i++) {
            streak[i] = new Rectangle(60, 2, streakFill);
            streak[i].setVisible(false);
            streak[i].setMouseTransparent(true);
            root.getChildren().add(streak[i]);
        }

        BinType[] types = BinType.values();
        for (int i = 0; i < 5; i++) {
            bins[i] = Sprites.view("bins/" + types[i].sprite() + ".png");
            bins[i].setLayoutX(54 + i * 132);
            bins[i].setLayoutY(Ui.H - 58);
            root.getChildren().add(bins[i]);
        }

        for (int i = 0; i < PETALS; i++) {
            boolean leaf = rnd.nextInt(4) == 0;
            petal[i] = new Rectangle(leaf ? 6 : 3, 3, leaf ? Color.web("#b6e68a") : PETAL_COLORS[rnd.nextInt(PETAL_COLORS.length)]);
            petal[i].setMouseTransparent(true);
            petalX[i] = rnd.nextDouble() * Ui.W;
            petalY[i] = 150 + rnd.nextDouble() * 290;
            petalSpeed[i] = 0.6 + rnd.nextDouble() * 0.8;
            petalPhase[i] = rnd.nextDouble() * Math.PI * 2;
            root.getChildren().add(petal[i]);
        }

        Ui.Label title = new Ui.Label("ECOQUEST", 32, Ui.WHITE);
        title.setLayoutX((Ui.W - title.textWidth()) / 2);
        title.setLayoutY(26);
        Ui.Label sub = new Ui.Label("SORT. CLEAN. RESCUE.", 11, Ui.WHITE);
        sub.setLayoutX((Ui.W - sub.textWidth()) / 2);
        sub.setLayoutY(74);
        wallet = new Ui.Label("COINS " + app.save().wallet, 11, Ui.INK);
        wallet.setLayoutX(26);
        wallet.setLayoutY(Ui.H - 100);

        boolean hasSave = app.save().hasPlaythrough();
        List<MenuBox.Entry> entries = new ArrayList<>();
        if (hasSave) {
            entries.add(new MenuBox.Entry("START GAME", app::showLevelSelect));
            entries.add(new MenuBox.Entry("GAME MODES", app::showModes));
            entries.add(new MenuBox.Entry("NEW GAME", app::newGame));
        } else {
            entries.add(new MenuBox.Entry("NEW GAME", app::newGame));
            entries.add(new MenuBox.Entry("GAME MODES", app::showModes));
        }
        if (hasSave) entries.add(new MenuBox.Entry("CONTINUE", app::continueGame));
        entries.add(new MenuBox.Entry("HOW TO PLAY", app::showHowTo));
        entries.add(new MenuBox.Entry("COSMETICS SHOP", app::showShop));
        entries.add(new MenuBox.Entry("ATTRIBUTES", app::showAttributesFromMenu));
        entries.add(new MenuBox.Entry("SETTINGS", app::showSettings));
        entries.add(new MenuBox.Entry("QUIT", () -> System.exit(0)));
        menu = new MenuBox(null, entries, 300, 30);
        for (int i = 0; i < entries.size(); i++) {
            if (hasSave && entries.get(i).label().equals("CONTINUE")) menu.setIndex(i);
            else if (!hasSave && entries.get(i).label().equals("NEW GAME")) menu.setIndex(i);
        }
        menu.setLayoutX((Ui.W - 300) / 2.0);
        menu.setLayoutY(104);
        root.getChildren().addAll(title, sub, menu);
    }

    @Override
    public void update(double tpf) {
        t += tpf;
        menu.update(tpf);
        for (int i = 0; i < 5; i++) bins[i].setTranslateY(Math.round(Math.sin(t * 2 + i) * 3));
        updateWind(tpf);
    }

    /** Gentle breeze plus an occasional gust; sets {@link #wind} (about 0.2 calm .. 1.5 gust) and drives every effect. */
    private void updateWind(double tpf) {
        if (gustT < 0) {
            nextGust -= tpf;
            if (nextGust <= 0) { gustT = 0; gustLen = 3.2 + rnd.nextDouble() * 2.0; }
        } else {
            gustT += tpf;
            if (gustT >= gustLen) { gustT = -1; nextGust = 3.0 + rnd.nextDouble() * 4.0; }
        }
        double gust = gustT < 0 ? 0 : Math.pow(Math.sin(Math.PI * gustT / gustLen), 2);
        wind = 0.35 + 0.15 * Math.sin(t * 0.5) + gust;

        swayPhase += tpf * (1.4 + 1.2 * wind);
        for (int b = 0; b < BANDS; b++) {
            for (int i = 0; i < STRIPS; i++) {
                double wave = Math.sin(swayPhase - i * 0.55 - b * 0.4);
                shears[b][i].setX(-SWAY[b] * (0.6 * wind + (0.4 + 0.6 * wind) * wave));
            }
        }

        sunGlow.setOpacity(0.78 + 0.22 * Math.sin(t * 0.9));

        for (int i = 0; i < clouds.length; i++) {
            cloudX[i] += CLOUD_SPEED[i] * (0.5 + wind) * tpf;
            double w = clouds[i].getImage().getWidth();
            if (cloudX[i] > Ui.W) cloudX[i] = -w;
            clouds[i].setLayoutX(Math.round(cloudX[i]));
        }

        if (rnd.nextDouble() < tpf * (0.5 + 14 * gust)) spawnStreak();
        for (int i = 0; i < STREAKS; i++) {
            if (!streak[i].isVisible()) continue;
            streakAge[i] += tpf;
            if (streakAge[i] >= streakLife[i]) { streak[i].setVisible(false); continue; }
            double k = streakAge[i] / streakLife[i];
            streak[i].setLayoutX(streak[i].getLayoutX() + streakV[i] * tpf);
            streak[i].setLayoutY(Math.round(streakY[i] + 6 * Math.sin(streakAge[i] * 3 + streakPhase[i])));
            streak[i].setOpacity(0.55 * Math.sin(Math.PI * k));
        }

        for (int i = 0; i < PETALS; i++) {
            petalX[i] += (24 + 60 * wind) * petalSpeed[i] * tpf;
            if (petalX[i] > Ui.W + 8) {
                petalX[i] = -8;
                petalY[i] = 150 + rnd.nextDouble() * 290;
            }
            petal[i].setLayoutX(Math.round(petalX[i]));
            petal[i].setLayoutY(Math.round(petalY[i] + 10 * Math.sin(t * 1.6 * petalSpeed[i] + petalPhase[i])));
            petal[i].setRotate(50 * Math.sin(t * 2.2 + petalPhase[i]));
        }
    }

    private void spawnStreak() {
        for (int i = 0; i < STREAKS; i++) {
            if (streak[i].isVisible()) continue;
            double w = 40 + rnd.nextDouble() * 80;
            double v = (260 + rnd.nextDouble() * 160) * (0.6 + 0.5 * wind);
            streak[i].setWidth(w);
            streak[i].setHeight(rnd.nextBoolean() ? 2 : 3);
            streak[i].setLayoutX(-w - rnd.nextDouble() * 60);
            streakY[i] = 40 + rnd.nextDouble() * 340;
            streakV[i] = v;
            streakAge[i] = 0;
            streakLife[i] = (Ui.W + 2 * w + 60) / v;
            streakPhase[i] = rnd.nextDouble() * Math.PI * 2;
            streak[i].setOpacity(0);
            streak[i].setVisible(true);
            return;
        }
    }

    @Override
    public void onDirection(Direction d) {
        if (d == Direction.UP) menu.move(-1);
        else if (d == Direction.DOWN) menu.move(1);
        else return;
        app.sfx(Sfx.CURSOR);
    }

    @Override
    public void onConfirm() {
        app.sfx(menu.isEnabled(menu.index()) ? Sfx.SELECT : Sfx.DENY);
        menu.confirm();
    }

    /** The title song keeps playing on this screen. */
    @Override
    public boolean titleMusic() { return true; }
}
