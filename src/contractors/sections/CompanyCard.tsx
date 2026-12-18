import { getCategoryLabel } from "../data";
import type { Company } from "../data";
import { ArrowIcon } from "../icons";
import { getCompanyDetail } from "../companyDetails";
import PartnerBadge from "../PartnerBadge";
import logoHexMarkGold from "../../assets/images/contractors/logo-hex-mark-gold.webp";
import premiumEmblem from "../../assets/images/contractors/premium-excellent-medal.webp";

type Props = {
  company: Company;
  /** 先頭の数枚だけ即時読み込みにする */
  eager?: boolean;
};

/** サムネイルの表示サイズ。全企業で同じ縦横比(16:10)にそろえる(素材は 1200×750 の WebP) */
const THUMB_WIDTH = 1200;
const THUMB_HEIGHT = 750;

/**
 * 掲載企業カード(企業を追加しても、このコンポーネントはそのまま再利用する)。
 * PC: 左にサムネイル、右に企業情報とボタン / SP: サムネイル → 企業情報 → ボタンの縦並び。
 * サムネイルが未設定の企業は、文字だけの1カラムで表示する。
 */
export default function CompanyCard({ company, eager = false }: Props) {
  const works = company.worksLabel ?? company.categories.map(getCategoryLabel).join("／");
  // 狭い幅で折り返すときは、都道府県と市区町村の間で改行する(市名の途中で切らない)
  const locationParts = company.location.match(/^(.+?[都道府県])(.+)$/);
  const hasImage = Boolean(company.image);
  // プレミアム掲載(有料掲載区分)のカードだけ、上部に黒×シャンパンゴールドの認定帯を付ける。通常掲載は従来どおり。
  const isPremium = company.isPremium === true;
  const frame = isPremium ? "rounded-[6px] overflow-hidden border-2 border-[#D4B565]" : "border border-[#d8d4ca]";
  const line = "border-[#d8d4ca]";
  const lineSoft = "border-[#e8e4da]";
  // プレミアムのサムネイルは本文エリアの上下中央に置く(SPはメダルがはみ出す分だけ余白を取る)
  const bodyLayout = hasImage
    ? isPremium
      ? "px-3.5 pt-8 pb-0 lg:grid lg:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] lg:items-center lg:gap-[34px] lg:p-[27px]"
      : "lg:grid lg:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] lg:gap-10 lg:p-8"
    : "";

  return (
    <article className={`${isPremium ? "bg-[#FFFCF5]" : "bg-white"} ${frame}`}>
      {isPremium && <PremiumBand />}
      <div className={`flex flex-col ${bodyLayout}`}>
      {hasImage &&
        (company.externalUrl ? (
          // 画像リンクは、ボタンと同じ行き先への補助リンク。キーボード操作は下のボタンに任せる(tabIndex=-1)
          <a
            href={company.externalUrl}
            target="_blank"
            rel="noopener noreferrer"
            tabIndex={-1}
            className={`relative block w-full ${isPremium ? "border" : "self-start border-b lg:border"} ${line}`}
          >
            <Thumbnail company={company} eager={eager} />
          </a>
        ) : (
          <div className={`relative w-full ${isPremium ? "border" : "self-start border-b lg:border"} ${line}`}>
            <Thumbnail company={company} eager={eager} />
          </div>
        ))}

      <div className={`flex flex-col flex-1 p-5 ${isPremium ? "px-1 pt-5 pb-5 lg:p-0" : hasImage ? "lg:p-0" : "lg:p-8"}`}>
        <div className={isPremium ? "flex flex-col lg:flex-row-reverse lg:items-start lg:justify-between lg:gap-6" : "contents"}>
        <div className="flex items-center justify-between gap-3 lg:shrink-0">
          {!isPremium && <PartnerBadge />}
          <p className={`text-[#1a1a1a] font-bold text-[14px] lg:text-[15px] ${isPremium ? "text-left lg:text-right" : "text-right"}`}>
            {locationParts ? (
              <>
                <span className="inline-block">{locationParts[1]}</span>
                <span className="inline-block">{locationParts[2]}</span>
              </>
            ) : (
              company.location
            )}
          </p>
        </div>

        <h3 className={`text-[#1a1a1a] font-black leading-[1.35] ${isPremium ? "mt-1 lg:mt-0 text-[26px] lg:text-[38px]" : "mt-5 text-[24px] lg:text-[30px]"}`}>{isPremium ? (
            <span className="flex items-stretch gap-2.5">
              <span aria-hidden="true" className="block w-[5px] my-[0.2em] bg-[#C9A24A]" />
              <span className="bg-[linear-gradient(transparent_70%,#FFD000_70%)] [box-decoration-break:clone]">{company.name}</span>
            </span>
          ) : (
            company.name
          )}
        </h3>
        </div>
        <p className="mt-3 text-[#333] text-[16px] leading-[1.85] [word-break:auto-phrase]">{company.summary}</p>

        <dl className={`mt-5 border-t ${line} text-[16px]`}>
          <div className={`flex flex-col gap-1 sm:flex-row sm:gap-4 py-3 border-b ${lineSoft}`}>
            <dt className="shrink-0 w-[88px] font-bold text-[#1a1a1a]">対応工事</dt>
            <dd className="text-[#333] leading-[1.7] [word-break:auto-phrase]">{works}</dd>
          </div>
          <div className={`flex flex-col gap-1 sm:flex-row sm:gap-4 py-3 border-b ${lineSoft}`}>
            <dt className="shrink-0 w-[88px] font-bold text-[#1a1a1a]">対応エリア</dt>
            <dd className="text-[#333] leading-[1.7] [word-break:auto-phrase]">{company.areaLabel}</dd>
          </div>
        </dl>

        <div className={`mt-auto pt-6 ${isPremium ? "lg:flex lg:justify-end" : ""}`}>
          {company.externalUrl ? (
            <a
              href={company.externalUrl}
              target="_blank"
              rel="noopener noreferrer"
              className={`inline-flex w-full sm:w-auto items-center justify-center gap-3 ${isPremium ? "h-[64px] lg:h-[72px] lg:text-[19px]" : "h-[60px]"} px-8 bg-[#FFD000] text-[#1a1a1a] font-black text-[17px] no-underline hover:brightness-95 transition-all`}
            >
              公式サイトを見る
              <ArrowIcon className="w-5 h-5" />
              <span className="sr-only">(別のウィンドウで開きます)</span>
            </a>
          ) : getCompanyDetail(company.slug) ? (
            <a
              href={`/contractors/${company.slug}`}
              className="inline-flex items-center gap-2 text-[#1a1a1a] font-black text-[17px] no-underline border-b-[3px] border-[#FFD000] pb-1 hover:gap-3 transition-all"
            >
              詳細を見る
              <ArrowIcon className="w-5 h-5" />
            </a>
          ) : (
            <p className="inline-flex items-center gap-2 text-[#555] font-bold text-[16px]">
              <span className="block w-6 h-[3px] bg-[#d8d4ca]" />
              企業ページは公開準備中です
            </p>
          )}
        </div>
      </div>
      </div>
    </article>
  );
}

/**
 * プレミアム掲載の認定帯(画像化せず HTML/CSS で組む)。マットブラック地+シャンパンゴールドの文字・装飾。
 * 親方ロゴは正式ロゴの形状のまま、ゴールド単色にした版(logo-hex-mark-gold.webp)を使う。
 */
function PremiumBand() {
  return (
    <div className="relative flex items-center gap-3 lg:gap-4 h-[50px] lg:h-[66px] pl-3 pr-4 lg:pl-5 bg-[#171717] text-[#E5C77B]">
      <img src={logoHexMarkGold} alt="親方ドットコム" width={222} height={264} className="h-[34px] lg:h-[46px] w-auto" />
      <span aria-hidden="true" className="block w-[2px] h-6 lg:h-8 bg-[#E5C77B]" />
      <p className="font-black text-[18px] lg:text-[30px] leading-none tracking-[0.1em] whitespace-nowrap">PREMIUM PARTNER</p>
      <span aria-hidden="true" className="absolute right-4 lg:right-6 top-1/2 -translate-y-1/2 flex gap-[5px]">
        <span className="block w-[3px] lg:w-[4px] h-[30px] lg:h-[44px] bg-[#E5C77B] rotate-[35deg]" />
        <span className="block w-[3px] lg:w-[4px] h-[30px] lg:h-[44px] bg-[#E5C77B] rotate-[35deg]" />
      </span>
    </div>
  );
}

/** 優良施工店メダルの素材サイズ。480×427 の透過WebP(表示はサムネイル幅の34.5%。素材は透過余白を切り詰め済みなので、画像幅=メダルの実寸) */
const EMBLEM_WIDTH = 480;
const EMBLEM_HEIGHT = 427;

function Thumbnail({ company, eager }: { company: Company; eager: boolean }) {
  return (
    <>
      <ThumbnailImage company={company} eager={eager} />
      {company.isPremium && (
        <img
          src={premiumEmblem}
          alt="優良施工店"
          width={EMBLEM_WIDTH}
          height={EMBLEM_HEIGHT}
          loading={eager ? "eager" : "lazy"}
          decoding="async"
          className="absolute -top-[15%] lg:-top-[24%] -left-[3.5%] w-[34.5%] h-auto"
        />
      )}
    </>
  );
}

function ThumbnailImage({ company, eager }: { company: Company; eager: boolean }) {
  return (
    <img
      src={company.image}
      alt={company.imageAlt ?? ""}
      width={THUMB_WIDTH}
      height={THUMB_HEIGHT}
      loading={eager ? "eager" : "lazy"}
      decoding="async"
      className="block w-full aspect-[16/10] object-cover object-top"
    />
  );
}
