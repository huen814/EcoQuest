package com.codevibers.ecoquest.view;

import com.codevibers.ecoquest.EcoQuestApp;
import com.codevibers.ecoquest.model.LevelConfig;
import com.codevibers.ecoquest.model.Levels;
import com.codevibers.ecoquest.model.Sfx;

public final class LevelSelectScreen extends ListScreen {
    public LevelSelectScreen(EcoQuestApp app) {
        super(app, "SELECT LEVEL");
        index = Math.min(app.save().unlocked, Levels.CAMPAIGN.size() - 1);
        Ui.Label hint = new Ui.Label("LV " + app.save().level + "  SPACE: ATTRIBUTES", 10, Ui.FRAME_IN);
        hint.setLayoutX(Ui.W - 36 - hint.textWidth());
        hint.setLayoutY(26);
        root.getChildren().add(hint);
    }

    @Override
    public void onAction2() {
        app.sfx(Sfx.SELECT);
        app.showAttributes();
    }

    @Override int rowCount() { return Levels.CAMPAIGN.size(); }
    @Override boolean enabled(int i) { return i <= app.save().unlocked; }

    @Override String left(int i) { return (i + 1) + " " + Levels.CAMPAIGN.get(i).name.toUpperCase(); }

    @Override String right(int i) {
        if (!enabled(i)) return "LOCKED";
        int s = app.save().stars[i];
        return Levels.CAMPAIGN.get(i).difficulty.toUpperCase() + " " + "*".repeat(s) + "-".repeat(3 - s);
    }

    @Override String describe(int i) {
        LevelConfig c = Levels.CAMPAIGN.get(i);
        return enabled(i) ? c.story[0] + "\nTARGET " + c.target + " POINTS. " + c.tip.toUpperCase() : "CLEAR THE PREVIOUS LEVEL TO UNLOCK.";
    }

    @Override void pick(int i) {
        if (!enabled(i)) { app.sfx(Sfx.DENY); return; }
        app.sfx(Sfx.SELECT);
        // A boss is still waiting after an earlier level: it comes first, exactly like CONTINUE, so Level Select cannot skip it.
        int waiting = app.save().bossAfter;
        BossDef boss = waiting >= 0 ? BossDef.after(waiting) : null;
        if (boss != null && boss != BossDef.QUEEN_MUCK && i > waiting) {
            app.showBoss(boss, () -> app.startLevel(Levels.CAMPAIGN.get(i), i));
            return;
        }
        app.startLevel(Levels.CAMPAIGN.get(i), i);
    }
}
