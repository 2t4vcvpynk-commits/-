// 人生五打席: ランキングに載せる名前の検査
// 記号や空白をはさんだり、カタカナ・全角にしたりしても見つかるように、そろえてから調べる
const fold = (s) => s.normalize('NFKC').toLowerCase()
  .replace(/[ァ-ヶ]/g, (c) => String.fromCharCode(c.charCodeAt(0) - 0x60))
  .replace(/[^\p{L}\p{N}ー]/gu, '');
const leet = (s) => s.replace(/[013457@$]/g, (c) => ({ 0: 'o', 1: 'i', 3: 'e', 4: 'a', 5: 's', 7: 't', '@': 'a', $: 's' })[c]);

// どこかに含まれていたら不可
const HAS = ['死ね', '氏ね', '殺す', '殺し', 'ころす', 'きちがい', '気違い', '知的障害', '池沼', 'がいじ', 'ちょん公', 'チャンコロ', '土人', 'えた非人', 'くろんぼ',
  'ちんこ', 'ちんぽ', 'ちんちん', 'まんこ', 'おめこ', 'せっくす', 'おなにー', 'ふぇら', 'きんたま', 'おっぱい', 'れいぷ', '強姦', '痴漢', '援交', 'ぱぱ活', '児ぽ', 'ろりこん', '売春', '中出し', '精子', 'ざーめん',
  '覚醒剤', '大麻', '自殺', 'ひとらー', 'なちす', 'おうむ真理教', '出会い系', 'line交換', '副業', '儲かる',
  'fuck', 'shit', 'nigger', 'nigga', 'faggot', 'cunt', 'bitch', 'porn', 'pussy', 'penis', 'vagina', 'hitler', 'rapist'].map(fold);
// まるごと一致したときだけ不可(「よしね」などを巻き込まない)
const IS = ['しね', 'ころせ', 'うんこ', 'くそ', 'ばか', 'sex', 'rape', 'nazi', 'dick', 'ass', '運営', '公式', '管理人', '管理者', 'admin', 'administrator', 'official', 'null', 'undefined'].map(fold);

// 実在の政治家・独裁者・事件の犯人・宗教・運営者のふり(2026-12-31 に追加)。党や国に関係なく同じ扱い。野球選手などの名前は止めない
// どこかに含まれていたら不可
const WHO_HAS = ['毛沢東', '毛澤東', '毛泽东', 'もうたくとう', 'まおつぉーとん', '習近平', '习近平', 'しゅうきんぺい', '金日成', '金正日', '金正恩', 'きむじょんうん', 'きむじょんいる', 'きむいるそん',
  'ひっとらー', 'むっそりーに', 'ぽるぽと', 'ポル・ポト', 'ぷーちん', 'びんらでぃん', 'ばいでん', 'ぜれんすきー', 'ねたにやふ', 'ねたにあふ',
  '安倍晋三', '菅義偉', '岸田文雄', '石破茂', '高市早苗', '小泉進次郎', '麻生太郎', 'あべしんぞう', 'すがよしひで', 'きしだふみお', 'いしばしげる', 'たかいちさなえ', 'こいずみしんじろう', 'あそうたろう',
  '麻原彰晃', '松本智津夫', '山上徹也', 'あさはらしょうこう', 'まつもとちづお', 'やまがみてつや', '創価学会', 'そうかがっかい', '池田大作', 'いけだだいさく', 'ドパ筑前煮', 'どぱちくぜんに'].map(fold);
// まるごと一致したときだけ不可(トレーニング・スターリング・天皇杯・カードのトランプなどを巻き込まない)
const WHO_IS = ['スターリン', 'レーニン', 'フセイン', 'トランプ', 'ドナルドトランプ', 'オバマ', 'バラクオバマ', 'オウム', '植松聖', 'うえまつさとし', '天皇', '天皇陛下'].map(fold);
const who = (x) => WHO_IS.includes(x) || WHO_HAS.some((w) => x.includes(w));
const seen = new Map();
/** 後から使えなくした名前か(もう付けている人を順位から外すため)。何度も聞かれるので答えを覚えておく */
export function bannedName(name) {
  if (!name) return false;
  let v = seen.get(name);
  if (v === undefined) { if (seen.size > 20000) seen.clear(); seen.set(name, v = who(fold(name))); }
  return v;
}

/** @returns {{ok:true,name:string}|{ok:false,why:string}} */
export function checkName(raw) {
  if (typeof raw !== 'string') return { ok: false, why: '名前を入れてください' };
  const name = raw.normalize('NFKC').replace(/[\p{C}\p{M}\u200b-\u200f\u2060\ufeff\u3164]/gu, '').replace(/\s+/g, ' ').trim();
  const len = [...name].length;
  if (!len) return { ok: false, why: '名前を入れてください' };
  if (len > 10) return { ok: false, why: '名前は10文字までです' };
  const f = fold(name);
  if (!f) return { ok: false, why: '文字か数字を入れてください' };
  if (who(f)) return { ok: false, why: 'その名前は使えません' };
  if (/https?|www|\.(com|net|jp|io|gg|me|org)|[@＠]/i.test(name)) return { ok: false, why: 'URLやアカウント名は使えません' };
  if (/\d{7,}/.test(f)) return { ok: false, why: '長い数字は使えません' };
  for (const x of [f, leet(f)]) {
    const flat = x.replace(/(.)\1{2,}/gu, '$1').replace(/ー/g, '');
    if (IS.includes(x) || IS.includes(flat) || HAS.some((w) => x.includes(w) || flat.includes(w))) return { ok: false, why: 'その名前は使えません' };
  }
  return { ok: true, name };
}
