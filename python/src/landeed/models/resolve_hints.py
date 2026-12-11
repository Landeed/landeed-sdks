from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResolveHints")


@_attrs_define
class ResolveHints:
    """
    Attributes:
        state (None | str | Unset):
        village (None | str | Unset):
        subdistrict (None | str | Unset):
        district (None | str | Unset):
        sro (None | str | Unset):
        address_id (int | None | Unset):
        survey (None | str | Unset):
        khata (None | str | Unset):
        khasra (None | str | Unset):
        cts (None | str | Unset):
        door (None | str | Unset):
        plot (None | str | Unset):
        patta (None | str | Unset):
        mutation (None | str | Unset):
        khewat (None | str | Unset):
        khatian (None | str | Unset):
        dag (None | str | Unset):
        holding (None | str | Unset):
        property_ (None | str | Unset):
        registration (None | str | Unset):
    """

    state: None | str | Unset = UNSET
    village: None | str | Unset = UNSET
    subdistrict: None | str | Unset = UNSET
    district: None | str | Unset = UNSET
    sro: None | str | Unset = UNSET
    address_id: int | None | Unset = UNSET
    survey: None | str | Unset = UNSET
    khata: None | str | Unset = UNSET
    khasra: None | str | Unset = UNSET
    cts: None | str | Unset = UNSET
    door: None | str | Unset = UNSET
    plot: None | str | Unset = UNSET
    patta: None | str | Unset = UNSET
    mutation: None | str | Unset = UNSET
    khewat: None | str | Unset = UNSET
    khatian: None | str | Unset = UNSET
    dag: None | str | Unset = UNSET
    holding: None | str | Unset = UNSET
    property_: None | str | Unset = UNSET
    registration: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        state: None | str | Unset
        if isinstance(self.state, Unset):
            state = UNSET
        else:
            state = self.state

        village: None | str | Unset
        if isinstance(self.village, Unset):
            village = UNSET
        else:
            village = self.village

        subdistrict: None | str | Unset
        if isinstance(self.subdistrict, Unset):
            subdistrict = UNSET
        else:
            subdistrict = self.subdistrict

        district: None | str | Unset
        if isinstance(self.district, Unset):
            district = UNSET
        else:
            district = self.district

        sro: None | str | Unset
        if isinstance(self.sro, Unset):
            sro = UNSET
        else:
            sro = self.sro

        address_id: int | None | Unset
        if isinstance(self.address_id, Unset):
            address_id = UNSET
        else:
            address_id = self.address_id

        survey: None | str | Unset
        if isinstance(self.survey, Unset):
            survey = UNSET
        else:
            survey = self.survey

        khata: None | str | Unset
        if isinstance(self.khata, Unset):
            khata = UNSET
        else:
            khata = self.khata

        khasra: None | str | Unset
        if isinstance(self.khasra, Unset):
            khasra = UNSET
        else:
            khasra = self.khasra

        cts: None | str | Unset
        if isinstance(self.cts, Unset):
            cts = UNSET
        else:
            cts = self.cts

        door: None | str | Unset
        if isinstance(self.door, Unset):
            door = UNSET
        else:
            door = self.door

        plot: None | str | Unset
        if isinstance(self.plot, Unset):
            plot = UNSET
        else:
            plot = self.plot

        patta: None | str | Unset
        if isinstance(self.patta, Unset):
            patta = UNSET
        else:
            patta = self.patta

        mutation: None | str | Unset
        if isinstance(self.mutation, Unset):
            mutation = UNSET
        else:
            mutation = self.mutation

        khewat: None | str | Unset
        if isinstance(self.khewat, Unset):
            khewat = UNSET
        else:
            khewat = self.khewat

        khatian: None | str | Unset
        if isinstance(self.khatian, Unset):
            khatian = UNSET
        else:
            khatian = self.khatian

        dag: None | str | Unset
        if isinstance(self.dag, Unset):
            dag = UNSET
        else:
            dag = self.dag

        holding: None | str | Unset
        if isinstance(self.holding, Unset):
            holding = UNSET
        else:
            holding = self.holding

        property_: None | str | Unset
        if isinstance(self.property_, Unset):
            property_ = UNSET
        else:
            property_ = self.property_

        registration: None | str | Unset
        if isinstance(self.registration, Unset):
            registration = UNSET
        else:
            registration = self.registration

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if village is not UNSET:
            field_dict["village"] = village
        if subdistrict is not UNSET:
            field_dict["subdistrict"] = subdistrict
        if district is not UNSET:
            field_dict["district"] = district
        if sro is not UNSET:
            field_dict["sro"] = sro
        if address_id is not UNSET:
            field_dict["address_id"] = address_id
        if survey is not UNSET:
            field_dict["survey"] = survey
        if khata is not UNSET:
            field_dict["khata"] = khata
        if khasra is not UNSET:
            field_dict["khasra"] = khasra
        if cts is not UNSET:
            field_dict["cts"] = cts
        if door is not UNSET:
            field_dict["door"] = door
        if plot is not UNSET:
            field_dict["plot"] = plot
        if patta is not UNSET:
            field_dict["patta"] = patta
        if mutation is not UNSET:
            field_dict["mutation"] = mutation
        if khewat is not UNSET:
            field_dict["khewat"] = khewat
        if khatian is not UNSET:
            field_dict["khatian"] = khatian
        if dag is not UNSET:
            field_dict["dag"] = dag
        if holding is not UNSET:
            field_dict["holding"] = holding
        if property_ is not UNSET:
            field_dict["property"] = property_
        if registration is not UNSET:
            field_dict["registration"] = registration

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_state(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        state = _parse_state(d.pop("state", UNSET))

        def _parse_village(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        village = _parse_village(d.pop("village", UNSET))

        def _parse_subdistrict(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subdistrict = _parse_subdistrict(d.pop("subdistrict", UNSET))

        def _parse_district(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        district = _parse_district(d.pop("district", UNSET))

        def _parse_sro(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sro = _parse_sro(d.pop("sro", UNSET))

        def _parse_address_id(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        address_id = _parse_address_id(d.pop("address_id", UNSET))

        def _parse_survey(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        survey = _parse_survey(d.pop("survey", UNSET))

        def _parse_khata(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        khata = _parse_khata(d.pop("khata", UNSET))

        def _parse_khasra(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        khasra = _parse_khasra(d.pop("khasra", UNSET))

        def _parse_cts(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cts = _parse_cts(d.pop("cts", UNSET))

        def _parse_door(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        door = _parse_door(d.pop("door", UNSET))

        def _parse_plot(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plot = _parse_plot(d.pop("plot", UNSET))

        def _parse_patta(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        patta = _parse_patta(d.pop("patta", UNSET))

        def _parse_mutation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mutation = _parse_mutation(d.pop("mutation", UNSET))

        def _parse_khewat(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        khewat = _parse_khewat(d.pop("khewat", UNSET))

        def _parse_khatian(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        khatian = _parse_khatian(d.pop("khatian", UNSET))

        def _parse_dag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dag = _parse_dag(d.pop("dag", UNSET))

        def _parse_holding(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        holding = _parse_holding(d.pop("holding", UNSET))

        def _parse_property_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        property_ = _parse_property_(d.pop("property", UNSET))

        def _parse_registration(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        registration = _parse_registration(d.pop("registration", UNSET))

        resolve_hints = cls(
            state=state,
            village=village,
            subdistrict=subdistrict,
            district=district,
            sro=sro,
            address_id=address_id,
            survey=survey,
            khata=khata,
            khasra=khasra,
            cts=cts,
            door=door,
            plot=plot,
            patta=patta,
            mutation=mutation,
            khewat=khewat,
            khatian=khatian,
            dag=dag,
            holding=holding,
            property_=property_,
            registration=registration,
        )

        return resolve_hints
