import { getCategoryLabel } from "../data";
import type { Company } from "../data";
import { ArrowIcon } from "../icons";
import { getCompanyDetail } from "../companyDetails";
import PartnerBadge from "../PartnerBadge";
import premiumEmblem from "../../assets/images/contractors/premium-partner-badge.webp";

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
  // プレミアム掲載(有料掲載区分)のカードだけ、ゴールドの外枠+淡いシャンパンゴールドの背景にする。通常掲載は従来どおり。
  const isPremium = company.isPremium === true;
  const frame = isPremium ? "bg-[#FDFAF1] border-[2px] border-[#C9A24A]" : "bg-white border border-[#d8d4ca]";
  const line = isPremium ? "border-[#E6D8AE]" : "border-[#d8d4ca]";
  const lineSoft = isPremium ? "border-[#EFE4C2]" : "border-[#e8e4da]";

  return (
    <article
      className={`${frame} flex flex-col ${hasImage ? "lg:grid lg:grid-cols-[minmax(0,5fr)_minmax(0,7fr)] lg:gap-10 lg:p-8" : ""}`}
    >
      {hasImage &&
        (company.externalUrl ? (
          // 画像リンクは、ボタンと同じ行き先への補助リンク。キーボード操作は下のボタンに任せる(tabIndex=-1)
          <a
            href={company.externalUrl}
            target="_blank"
            rel="noopener noreferrer"
            tabIndex={-1}
            className={`relative block self-start w-full border-b ${line} lg:border`}
          >
            <Thumbnail company={company} eager={eager} />
          </a>
        ) : (
          <div className={`relative self-start w-full border-b ${line} lg:border`}>
            <Thumbnail company={company} eager={eager} />
          </div>
        ))}

      <div className={`flex flex-col flex-1 p-5 ${hasImage ? "lg:p-0" : "lg:p-8"}`}>
        <div className="flex items-center justify-between gap-3">
          <PartnerBadge premium={isPremium} />
          <p className="text-[#1a1a1a] font-bold text-[14px] lg:text-[15px] text-right">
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

        <h3 className="mt-5 text-[#1a1a1a] font-black leading-[1.35] text-[24px] lg:text-[30px]">{company.name}</h3>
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

        <div className="mt-auto pt-6">
          {company.externalUrl ? (
            <a
              href={company.externalUrl}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex w-full sm:w-auto items-center justify-center gap-3 h-[60px] px-8 bg-[#FFD000] text-[#1a1a1a] font-black text-[17px] no-underline hover:brightness-95 transition-all"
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
    </article>
  );
}

/** プレミアム掲載(有料掲載区分)のエンブレムの素材サイズ。420×456 の透過WebP(表示は PC 140px / SP 110px) */
const EMBLEM_WIDTH = 420;
const EMBLEM_HEIGHT = 456;

function Thumbnail({ company, eager }: { company: Company; eager: boolean }) {
  return (
    <>
      <ThumbnailImage company={company} eager={eager} />
      {company.isPremium && (
        <img
          src={premiumEmblem}
          alt="プレミアムパートナー(有料掲載)"
          width={EMBLEM_WIDTH}
          height={EMBLEM_HEIGHT}
          loading={eager ? "eager" : "lazy"}
          decoding="async"
          className="absolute -top-3 -right-3 lg:-top-7 lg:-right-5 w-[110px] lg:w-[140px] h-auto drop-shadow-[0_3px_6px_rgba(90,60,0,0.35)]"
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
