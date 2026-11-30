package com.codevibers.ecoquest.view;

import java.util.List;

import com.codevibers.ecoquest.EcoQuestApp;
import com.codevibers.ecoquest.model.Direction;
import com.codevibers.ecoquest.model.Sfx;

import javafx.scene.Group;
import javafx.scene.paint.Color;
import javafx.scene.shape.Rectangle;

/**
 * Settings > Data > RESET ALL PROGRESS, which can only be reached from the main menu's settings. It erases coins, cosmetics,
 * story progress, boss unlocks and records, so it asks twice: a first warning, then a final "are you sure?" whose YES stays
 * locked for a few seconds. Both prompts default to the safe answer, and ESC always goes back to the settings.
 */
public final class ConfirmResetAllScreen extends Screen {
    private static final double LOCK_SECONDS = 3;
    private static final String YES = "YES, ERASE EVERYTHING";

    private final Ui.Label head;
    private final Ui.Label body;
    private final MenuBox first;
    private final MenuBox last;
    private int stage = 1;
    private double lock;

    public ConfirmResetAllScreen(EcoQuestApp app) {
        super(app);
        root.getChildren().add(Sprites.view("backdrop/title.png"));
        Rectangle dim = new Rectangle(Ui.W, Ui.H, Color.rgb(0, 0, 0, 0.55));

        Group panel = Ui.panel(Ui.W - 80, 150);
        panel.setLayoutX(40);
        panel.setLayoutY(60);
        head = new Ui.Label("RESET ALL PROGRESS?", 13, Ui.BAD);
        head.setLayoutX(70);
        head.setLayoutY(82);
        body = new Ui.Label("THIS ERASES ALL COINS, COSMETICS, STORY PROGRESS, BOSS UNLOCKS, BEST SCORES AND BEST TIMES.\nIT CANNOT BE UNDONE.", 10, Ui.INK);
        body.setLayoutX(70);
        body.setLayoutY(118);
        body.setWrap(Ui.W - 140);

        first = new MenuBox(null, List.of(
                new MenuBox.Entry("NO, GO BACK", app::showSettings),
                new MenuBox.Entry("CONTINUE", this::toFinalStage)), 300);
        last = new MenuBox(null, List.of(
                new MenuBox.Entry("NO, KEEP MY PROGRESS", app::showSettings),
                new MenuBox.Entry(YES, app::resetAllProgress)), 300);
        for (MenuBox m : new MenuBox[] { first, last }) {
            m.setLayoutX((Ui.W - 300) / 2.0);
            m.setLayoutY(240);
        }
        last.setVisible(false);
        root.getChildren().addAll(dim, panel, head, body, first, last);
    }

    private MenuBox menu() { return stage == 1 ? first : last; }

    /** The second prompt: same safe default, and the YES entry cannot be chosen until the countdown ends. */
    private void toFinalStage() {
        stage = 2;
        lock = LOCK_SECONDS;
        head.setText("ARE YOU ABSOLUTELY SURE?");
        body.setText("EVERYTHING YOU HAVE EARNED WILL BE GONE FOR GOOD.\nSETTINGS LIKE VOLUME AND DISPLAY ARE KEPT.");
        first.setVisible(false);
        last.setVisible(true);
        last.setIndex(0);
        last.setEnabled(1, false);
        last.setLabel(1, YES + " (" + (int) Math.ceil(lock) + ")");
    }

    @Override
    public void update(double tpf) {
        menu().update(tpf);
        if (stage == 2 && lock > 0) {
            lock -= tpf;
            boolean ready = lock <= 0;
            last.setEnabled(1, ready);
            last.setLabel(1, ready ? YES : YES + " (" + (int) Math.ceil(lock) + ")");
        }
    }

    @Override
    public void onDirection(Direction d) {
        if (d == Direction.UP) menu().move(-1);
        else if (d == Direction.DOWN) menu().move(1);
        else return;
        app.sfx(Sfx.CURSOR);
    }

    @Override
    public void onConfirm() {
        MenuBox m = menu();
        if (!m.isEnabled(m.index())) { app.sfx(Sfx.DENY); return; }
        app.sfx(Sfx.SELECT);
        m.confirm();
    }

    @Override
    public void onCancel() { app.showSettings(); }

    /** The title song keeps playing on this screen. */
    @Override
    public boolean titleMusic() { return true; }
}
