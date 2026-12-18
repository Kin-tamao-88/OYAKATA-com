import torayaFv from "../assets/images/contractors/partners/toraya-fv.webp";
import totalCleanproFv from "../assets/images/contractors/partners/total-cleanpro-fv.webp";

/* ────────────────────────────────────────────────
 * 親方ドットコム パートナーズ データ定義
 * 掲載企業は COMPANIES 配列に追加するだけで一覧・絞り込みに反映される。
 * ──────────────────────────────────────────────── */

export type CategoryId =
  | "exterior"
  | "reform"
  | "electric"
  | "exterior-work"
  | "plumbing"
  | "interior"
  | "cleaning"
  | "other";

export type Category = {
  id: CategoryId;
  label: string;
};

export const CATEGORIES: Category[] = [
  { id: "exterior", label: "外壁塗装・屋根工事" },
  { id: "reform", label: "リフォーム・リノベーション" },
  { id: "electric", label: "電気工事" },
  { id: "exterior-work", label: "外構・エクステリア" },
  { id: "plumbing", label: "水道・設備工事" },
  { id: "interior", label: "内装工事" },
  { id: "cleaning", label: "ハウスクリーニング" },
  { id: "other", label: "その他の工事" },
];

/** 将来の全国展開に備え、地域区分ごとに都道府県を持たせる。 */
export type AreaGroup = {
  region: string;
  prefectures: string[];
};

export const AREA_GROUPS: AreaGroup[] = [
  {
    region: "関東",
    prefectures: ["東京都", "神奈川県", "埼玉県", "千葉県", "茨城県", "栃木県", "群馬県"],
  },
  {
    region: "中部",
    prefectures: ["愛知県"],
  },
  {
    region: "関西",
    prefectures: ["大阪府", "兵庫県", "京都府"],
  },
];

export const ALL_PREFECTURES: string[] = AREA_GROUPS.flatMap((g) => g.prefectures);

export type Company = {
  /** 個別企業ページのURL用。一意であること。 */
  slug: string;
  name: string;
  /** 所在地(都道府県+市区町村) */
  location: string;
  categories: CategoryId[];
  /** 対応エリア(都道府県名。絞り込みに使用) */
  areas: string[];
  /** 対応エリアの表示用テキスト */
  areaLabel: string;
  /** 「対応工事」の表示を、カテゴリ名の連結ではなく企業の言い方にしたいときだけ指定する */
  worksLabel?: string;
  /** 企業の特徴を伝える短い紹介文 */
  summary: string;
  /**
   * カードのサムネイル。公式サイト(または掲載LP)のFVを、1200×750(16:10)のWebPにして
   * src/assets/images/contractors/partners/<slug>-fv.webp に置き、import して設定する。
   * 未設定なら、カードは写真なしの文字だけのレイアウトになる。
   */
  image?: string;
  imageAlt?: string;
  /**
   * 一覧のカードから直接遷移する外部サイト(掲載企業のLP)のURL。
   * 指定した企業は個別ページ(/contractors/<slug>)を作らず、カードのボタンがこのURLへ遷移する。
   */
  externalUrl?: string;
  /** 構造化データ(LocalBusiness)用。確認できた事実だけを入れる */
  schema?: {
    postalCode: string;
    region: string;
    locality: string;
    streetAddress: string;
  };
  /**
   * プレミアム掲載(有料掲載区分)の企業なら true。サムネイル右上にプレミアムパートナーのエンブレムを出す。
   * 契約状況に応じて切り替える。未設定は false(通常掲載)。
   * 有料掲載の区分を示すもので、施工品質の認定・保証を表すものではない。
   */
  isPremium?: boolean;
  /** 開発用サンプルなら true。本番データに差し替える際は false にする。 */
  isSample: boolean;
};

const categoryLabelMap = new Map(CATEGORIES.map((c) => [c.id, c.label]));

export function getCategoryLabel(id: CategoryId): string {
  return categoryLabelMap.get(id) ?? "";
}

/* 掲載企業。実在のパートナーのみ追加する(ダミー・架空の企業は載せない)。
 * 0件の間は一覧が「提携パートナーを順次ご紹介します」の案内になり、絞り込みや件数は表示されない。
 * 追加するときは companyDetails.ts の COMPANY_DETAILS にも同じ slug で詳細を足す。 */
export const COMPANIES: Company[] = [
  {
    // 第1号パートナー。個別ページは作らず、一覧のカードから企業のLPへ直接遷移する。
    // 掲載内容は、クライアント現行サイト(https://www.tcp-2011.com 事業所概要・事業案内)で確認できた事実のみ。
    slug: "total-cleanpro",
    name: "トータルクリーンプロ",
    location: "埼玉県さいたま市西区",
    categories: ["cleaning"],
    areas: ["埼玉県", "東京都", "神奈川県", "千葉県"],
    areaLabel: "埼玉県・東京都・神奈川県・千葉県(一部エリアを除く)",
    summary:
      "さいたま市に拠点を置く清掃業者です。住まいのハウスクリーニングやエアコンクリーニングのほか、定期清掃・新築清掃にも対応しています。年中無休で、ご相談を受け付けています。",
    // 写真は、使用許可を確認できてから設定する(現在は写真なしで掲載)。
    // 遷移先・サムネイルはクライアントの公式サイト。当社制作のLPは /partners/total-clean-pro(vercel.json の rewrite)で別に公開している。
    image: totalCleanproFv,
    imageAlt: "トータルクリーンプロの公式サイトのファーストビュー。キッチンの写真と「クリーニングのプロフェッショナルが満足度と付加価値の高い清掃をプロデュース」のコピー",
    externalUrl: "https://www.tcp-2011.com/",
    schema: { postalCode: "331-0047", region: "埼玉県", locality: "さいたま市西区", streetAddress: "指扇3555-1" },
    isPremium: true,
    isSample: false,
  },
  {
    // 第2号パートナー。個別ページは作らず、公式サイトへ直接遷移する(既存の独自ドメインを維持)。
    // 掲載内容は、公式サイト(https://toraya-yasui.com 会社案内・トップ)で確認できた事実のみ。
    slug: "toraya",
    name: "塗良屋",
    location: "愛知県名古屋市北区",
    categories: ["exterior"],
    worksLabel: "外壁塗装／屋根塗装／防水工事",
    areas: ["愛知県"],
    areaLabel: "愛知県(名古屋市北区・守山区を拠点。その他のエリアもご相談ください)",
    summary:
      "名古屋市北区・守山区を拠点とする塗装会社です。外壁塗装・屋根塗装・防水工事に対応し、現地調査から施工、完了確認まで、代表が責任を持って対応しています。",
    image: torayaFv,
    imageAlt: "塗良屋の公式サイトのファーストビュー。外壁を塗装する職人と「帰るのが楽しみな家 新築のワクワクをもう一度」のコピー",
    externalUrl: "https://toraya-yasui.com/",
    schema: { postalCode: "462-0033", region: "愛知県", locality: "名古屋市北区", streetAddress: "金田町3-16-2" },
    isPremium: true,
    isSample: false,
  },
];

/** 掲載企業が1社以上あるか。0件のときは一覧・絞り込み・件数を出さない。 */
export const HAS_COMPANIES = COMPANIES.length > 0;

/** 検索・絞り込みUI(FVの検索、工事種類、エリア)を出すか。比べる相手がいない1社以下の間は出さない。 */
export const SHOW_FILTERS = COMPANIES.length >= 2;

export const HAS_SAMPLE_DATA = COMPANIES.some((c) => c.isSample);

export type CompanyFilter = {
  category: CategoryId | "";
  area: string;
};

export const EMPTY_FILTER: CompanyFilter = { category: "", area: "" };

export function filterCompanies(companies: Company[], filter: CompanyFilter): Company[] {
  return companies.filter(
    (c) =>
      (!filter.category || c.categories.includes(filter.category)) &&
      (!filter.area || c.areas.includes(filter.area)),
  );
}

export function countByCategory(companies: Company[], id: CategoryId): number {
  return companies.filter((c) => c.categories.includes(id)).length;
}

export function countByArea(companies: Company[], prefecture: string): number {
  return companies.filter((c) => c.areas.includes(prefecture)).length;
}
